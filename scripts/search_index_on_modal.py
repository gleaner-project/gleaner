"""Search the catalogue of standalone statements with the default recipe: vector retrieval, then reranking.

The statements, glosses and vectors of the case study are on a Modal volume; ARTIFACT_ID and
VECTORS name them. A query is embedded as given; the first `k_retrieve`
results are reranked with the same query text, and the best `k_return` are returned.

Deploy:  modal deploy scripts/search_index_on_modal.py
Call:    modal.Function.from_name('<app>-search', 'search').spawn(queries), where <app> is GLEANER_APP (default gleaner)
"""
import os

import modal

MODEL = 'Qwen/Qwen3-Embedding-8B'
RERANKER = 'Qwen/Qwen3-Reranker-8B'
INSTRUCTION = ('Instruct: Given a math search query, retrieve Lean 4 theorem statements '
               'that mathematically match the query\nQuery:')
TASK = 'Given a math search query, retrieve Lean 4 theorem statements that mathematically match the query'
ARTIFACT_ID = 'riemann-hypothesis-alpoge-0ca81d6'
VECTORS = 'vectors_cards_name_statement_gloss_qwen3_embedding_8b.npy'   # the 81,025 cards, in the order of statements.jsonl

image = (modal.Image.debian_slim(python_version='3.11')
         .pip_install('torch', 'transformers>=4.51', 'sentence-transformers>=3.0', 'accelerate'))
APP_NAME = os.environ.get('GLEANER_APP', 'gleaner')
app = modal.App(APP_NAME + '-search')
cache = modal.Volume.from_name(APP_NAME + '-hf', create_if_missing=True)
results = modal.Volume.from_name(os.environ.get('GLEANER_VOLUME', APP_NAME), create_if_missing=True)


@app.function(image=image, gpu='L40S', memory=32768, timeout=2 * 3600, volumes={'/cache': cache, '/out': results})
def search(queries: list, k_retrieve: int = 20, k_return: int = 5):
    """For each query text: the best results as [index, file, line, name, similarity, rerank score]."""
    import json, os, time
    os.environ['HF_HOME'] = '/cache'
    import numpy as np
    import torch
    from sentence_transformers import SentenceTransformer
    from transformers import AutoModelForCausalLM, AutoTokenizer
    t0 = time.time()
    folder = f'/out/{ARTIFACT_ID}'
    docs = [json.loads(line) for line in open(f'{folder}/statements.jsonl')]
    gloss = {}
    for line in open(f'{folder}/glosses_cards.jsonl'):
        g = json.loads(line)
        gloss[(g['file'], g['line'])] = g['gloss']
    docs = [d for d in docs if (d['file'], d['line']) in gloss]   # the statements that have a card
    texts = [d['name'] + ' ' + d['statement'] + '\n' + gloss.get((d['file'], d['line']), '') for d in docs]
    emb = torch.from_numpy(np.load(f'{folder}/{VECTORS}')).to('cuda')
    model = SentenceTransformer(MODEL, model_kwargs={'torch_dtype': torch.float16},
                                tokenizer_kwargs={'padding_side': 'left'}, device='cuda')
    model.max_seq_length = 512
    q = model.encode(queries, batch_size=16, prompt=INSTRUCTION, convert_to_tensor=True, normalize_embeddings=True)
    sim = q.float() @ emb.float().T
    best = torch.topk(sim, k_retrieve, dim=1)
    top, top_sim = best.indices.tolist(), best.values.tolist()
    del model, emb, sim
    torch.cuda.empty_cache()
    t1 = time.time()

    tok = AutoTokenizer.from_pretrained(RERANKER, padding_side='left')
    lm = AutoModelForCausalLM.from_pretrained(RERANKER, torch_dtype=torch.float16).to('cuda').eval()
    yes, no = tok.convert_tokens_to_ids('yes'), tok.convert_tokens_to_ids('no')
    prefix = ('<|im_start|>system\nJudge whether the Document meets the requirements based on the Query and the '
              'Instruct provided. Note that the answer can only be "yes" or "no".<|im_end|>\n<|im_start|>user\n')
    suffix = '<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n'
    out = []
    with torch.no_grad():
        for qi, candidates in enumerate(top):
            prompts = [prefix + f'<Instruct>: {TASK}\n<Query>: {queries[qi][:2000]}\n<Document>: {texts[i][:1500]}' + suffix
                       for i in candidates]
            scores = []
            for b in range(0, len(prompts), 20):
                batch = tok(prompts[b:b + 20], padding=True, truncation=True, max_length=2048, return_tensors='pt').to('cuda')
                logits = lm(**batch).logits[:, -1, :]
                scores += (logits[:, yes].float() - logits[:, no].float()).tolist()
            order = sorted(range(len(candidates)), key=lambda j: -scores[j])[:k_return]
            out.append([[candidates[j], docs[candidates[j]]['file'], docs[candidates[j]]['line'], docs[candidates[j]]['name'],
                         round(top_sim[qi][j], 4), round(scores[j], 3)] for j in order])
    return {'hits': out, 'statements': len(docs),
            'seconds': {'retrieval': round(t1 - t0), 'reranking': round(time.time() - t1)}}
