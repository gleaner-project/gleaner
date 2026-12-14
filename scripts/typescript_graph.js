// Write the two tables that gleaner_core.py reads for a TypeScript code base: declarations.csv and edges.csv.
//
// Units are the top-level declarations of every source file. A function is the unit whose
// interface and implementation are told apart: a reference from its signature is a `type`
// edge, a reference from its body is a `body` edge. Types, classes and constants are
// definitions. Names are resolved by the TypeScript compiler, not by matching text.
//
// Usage: node typescript_graph.js <repository root> <out dir>
const ts = require('typescript');
const fs = require('fs');
const path = require('path');

const root = path.resolve(process.argv[2]);
const out = path.resolve(process.argv[3]);
const SKIP_DIRS = new Set(['node_modules', '.git', 'dist', 'build', '.next', 'coverage']);
const isTest = (f) => /(\.test\.|\.spec\.|__tests__|\/tests?\/|integration-tests|\.config\.|\.d\.ts$)/.test(f);

function walk(dir, files, packages) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (SKIP_DIRS.has(e.name)) continue;
    const p = path.join(dir, e.name);
    if (e.isDirectory()) walk(p, files, packages);
    else if (/\.(ts|tsx)$/.test(e.name)) files.push(p);
    else if (e.name === 'package.json') packages.push(p);
  }
}
const all = [], packages = [];
walk(root, all, packages);
const files = all.filter((f) => !isTest(f.slice(root.length)));

// Workspace packages import one another by package name; map each name to its source folder.
const paths = {};
for (const p of packages) {
  const dir = path.dirname(p);
  let name;
  try { name = JSON.parse(fs.readFileSync(p, 'utf8')).name; } catch { continue; }
  if (!name || dir === root) continue;
  const index = ['src/index.ts', 'src/index.tsx', 'index.ts'].map((x) => path.join(dir, x)).find(fs.existsSync);
  if (index) { paths[name] = [index]; paths[name + '/*'] = [path.join(dir, 'src', '*')]; }
  const tsconfig = path.join(dir, 'tsconfig.json');
  if (fs.existsSync(tsconfig)) {
    const cfg = ts.readConfigFile(tsconfig, ts.sys.readFile).config || {};
    for (const [k, v] of Object.entries((cfg.compilerOptions || {}).paths || {})) {
      if (!paths[k]) paths[k] = v.map((x) => path.resolve(dir, x));
    }
  }
}
const options = {
  target: ts.ScriptTarget.ES2022, module: ts.ModuleKind.ESNext, moduleResolution: ts.ModuleResolutionKind.Bundler,
  jsx: ts.JsxEmit.Preserve, noEmit: true, skipLibCheck: true, strict: true, esModuleInterop: true, types: [],
  baseUrl: root, paths,
};
const program = ts.createProgram(files, options);
const checker = program.getTypeChecker();
const projectFiles = new Set(files.map((f) => path.resolve(f)));

const units = [];              // {name, kind, module, start, end, node}
const unitOf = new Map();      // declaration node -> unit index
function addUnit(sf, node, nameNode, kind) {
  const module = path.relative(root, sf.fileName).replace(/\.(ts|tsx)$/, '');
  const name = module + ':' + (nameNode ? nameNode.text : 'default');
  const start = sf.getLineAndCharacterOfPosition(node.getStart(sf)).line + 1;
  const end = sf.getLineAndCharacterOfPosition(node.getEnd()).line + 1;
  unitOf.set(node, units.length);
  units.push({ name, kind, module, start, end, node });
}
const isFunctionValue = (n) => n && (ts.isArrowFunction(n) || ts.isFunctionExpression(n));
for (const sf of program.getSourceFiles()) {
  if (!projectFiles.has(path.resolve(sf.fileName))) continue;
  for (const st of sf.statements) {
    if (ts.isFunctionDeclaration(st) && st.body) addUnit(sf, st, st.name, 'function');
    else if (ts.isClassDeclaration(st)) addUnit(sf, st, st.name, 'class');
    else if (ts.isInterfaceDeclaration(st) || ts.isTypeAliasDeclaration(st) || ts.isEnumDeclaration(st)) addUnit(sf, st, st.name, 'type');
    else if (ts.isVariableStatement(st)) {
      for (const d of st.declarationList.declarations) {
        if (ts.isIdentifier(d.name)) addUnit(sf, d, d.name, isFunctionValue(d.initializer) ? 'function' : 'constant');
      }
    }
  }
}
const seenNames = new Map();
for (const u of units) {   // overloads and merged declarations share a name: keep them apart
  const k = seenNames.get(u.name) || 0;
  seenNames.set(u.name, k + 1);
  if (k) u.name += '#' + (k + 1);
}

function unitOfDeclaration(decl) {
  for (let n = decl; n; n = n.parent) if (unitOf.has(n)) return unitOf.get(n);
  return -1;
}
const edges = new Set();
let resolved = 0, external = 0;
function link(src, symbol, kind) {
  if (!symbol) return;
  if (symbol.flags & ts.SymbolFlags.Alias) { try { symbol = checker.getAliasedSymbol(symbol); } catch { return; } }
  let inside = false;
  for (const d of symbol.declarations || []) {
    const dst = unitOfDeclaration(d);
    if (dst >= 0) { inside = true; if (dst !== src) edges.add(src + ',' + dst + ',' + kind); }
  }
  if (inside) resolved++; else external++;
}
function visit(src, node, kind) {
  if (!node) return;
  if (ts.isIdentifier(node)) { link(src, checker.getSymbolAtLocation(node), kind); return; }
  ts.forEachChild(node, (c) => visit(src, c, kind));
}
// The symbols a type is made of, to a small depth: the type the compiler inferred counts as part of the interface.
function typeSymbols(type, depth, acc) {
  if (!type || depth > 3) return acc;
  if (type.aliasSymbol) acc.push(type.aliasSymbol);
  if (type.symbol) acc.push(type.symbol);
  for (const t of type.aliasTypeArguments || []) typeSymbols(t, depth + 1, acc);
  if (type.flags & ts.TypeFlags.UnionOrIntersection) for (const t of type.types) typeSymbols(t, depth + 1, acc);
  if ((type.flags & ts.TypeFlags.Object) && (type.objectFlags & ts.ObjectFlags.Reference)) {
    for (const t of checker.getTypeArguments(type)) typeSymbols(t, depth + 1, acc);
  }
  return acc;
}
function visitFunction(src, fn) {
  for (const tp of fn.typeParameters || []) visit(src, tp, 'type');
  for (const p of fn.parameters) { visit(src, p.type, 'type'); visit(src, p.initializer, 'body'); if (!ts.isIdentifier(p.name)) visit(src, p.name, 'body'); }
  visit(src, fn.type, 'type');
  const sig = checker.getSignatureFromDeclaration(fn);
  if (sig && !fn.type) for (const s of typeSymbols(checker.getReturnTypeOfSignature(sig), 0, [])) link(src, s, 'type');
  visit(src, fn.body, 'body');
}
units.forEach((u, src) => {
  const n = u.node;
  if (u.kind === 'function') {
    if (ts.isFunctionDeclaration(n)) visitFunction(src, n);
    else { visit(src, n.type, 'type'); visitFunction(src, n.initializer); }
  } else if (u.kind === 'type') {
    ts.forEachChild(n, (c) => { if (c !== n.name) visit(src, c, 'type'); });
  } else if (u.kind === 'class') {
    for (const h of n.heritageClauses || []) visit(src, h, 'type');
    for (const tp of n.typeParameters || []) visit(src, tp, 'type');
    for (const m of n.members) {
      if (ts.isPropertyDeclaration(m)) { visit(src, m.type, 'type'); visit(src, m.initializer, 'body'); }
      else if (ts.isMethodDeclaration(m) || ts.isConstructorDeclaration(m) || ts.isGetAccessorDeclaration(m) || ts.isSetAccessorDeclaration(m)) {
        for (const tp of m.typeParameters || []) visit(src, tp, 'type');
        for (const p of m.parameters) { visit(src, p.type, 'type'); visit(src, p.initializer, 'body'); }
        visit(src, m.type, 'type'); visit(src, m.body, 'body');
      } else visit(src, m, 'body');
    }
  } else {
    visit(src, n.type, 'type');
    if (!n.type) for (const s of typeSymbols(checker.getTypeAtLocation(n.name), 0, [])) link(src, s, 'type');
    visit(src, n.initializer, 'body');
  }
});

fs.mkdirSync(out, { recursive: true });
const q = (s) => (/[",\n]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s);
fs.writeFileSync(path.join(out, 'declarations.csv'), 'name,kind,module,start_line,end_line\n' +
  units.map((u) => [q(u.name), u.kind, q(u.module), u.start, u.end].join(',')).join('\n') + '\n');
fs.writeFileSync(path.join(out, 'edges.csv'), 'src,dst,kind\n' +
  [...edges].map((e) => { const [s, d, k] = e.split(','); return [q(units[+s].name), q(units[+d].name), k].join(','); }).sort().join('\n') + '\n');
const count = {};
for (const u of units) count[u.kind] = (count[u.kind] || 0) + 1;
const lines = files.reduce((a, f) => a + fs.readFileSync(f, 'utf8').split('\n').length, 0);
console.log(JSON.stringify({ files: files.length, files_left_out_as_tests_or_configuration: all.length - files.length, lines,
  units: units.length, by_kind: count, edges: edges.size, references_inside_the_code_base: resolved,
  references_to_the_language_and_libraries: external, workspace_packages_mapped: Object.keys(paths).length }, null, 1));
