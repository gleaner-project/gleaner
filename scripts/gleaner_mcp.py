"""MCP server for the Gleaner results: tools that an agent can call. No model, no GPU.

MCP (Model Context Protocol) is the common way for an agent to call outside tools. This server
speaks it over standard input and output and wraps gleaner_query.py.

Usage:
    pip install mcp
    python scripts/gleaner_mcp.py

In an MCP client, register the command `python /path/to/Gleaner/scripts/gleaner_mcp.py`.
"""
import os
import sys

try:                                    # mcp 2.x
    from mcp.server.mcpserver import MCPServer
except ImportError:                     # mcp 1.x, where the class is called FastMCP
    from mcp.server.fastmcp import FastMCP as MCPServer

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gleaner_query import Catalogue  # noqa: E402
import gleaner_axioms  # noqa: E402

server = MCPServer('gleaner')
catalogue = Catalogue()


@server.tool()
def search_cards(query: str, k: int = 10) -> dict:
    """Find theorems of the Riemann Hypothesis proof by plain words (word match over name, description and
    object tags). Returns cards: Lean name, plain-language description, link to the source line, and where
    present the overlap check and the use tags. Use mathematical words, for example
    "determinant bounded by product of row norms". The result also lists the needs of applied fields that match
    the words, each with its best answer and the theorems that answer it."""
    return catalogue.find(query, k=min(max(k, 1), 25))


@server.tool()
def find_axioms(project_folder: str, k: int = 5) -> dict:
    """The facts that a Lean project on this machine assumes without proof (its `axiom` declarations), each with the
    theorems of the catalogue that match it best, and the steps to replace an axiom by a theorem. The project is read
    and not changed."""
    return gleaner_axioms.look_up(project_folder, min(max(k, 1), 25), catalogue)


@server.tool()
def get_card(name_or_id: str) -> list:
    """The whole card of a theorem, by its Lean name or its card id."""
    return catalogue.card(name_or_id)


@server.tool()
def get_statement(name_or_id: str) -> object:
    """The Lean statement of a theorem, fetched from the source repository (the catalogue holds no source text).
    Read it before relying on a description."""
    return catalogue.statement(name_or_id)


@server.tool()
def list_fields() -> list:
    """The 30 applied fields that have a page of results, with how many of their needs have a
    statement-level answer (a full statement or a special case, both judging models agreeing)."""
    return catalogue.fields()


@server.tool()
def get_field(field: str, need: str = '') -> dict:
    """The mathematical facts a field relies on (its needs) and the theorems that answer each of them.
    Pass a need identifier such as L3 to get every theorem for that need."""
    return catalogue.field(field, need or None)


@server.tool()
def get_fact(id_or_words: str = '') -> list:
    """A headline number of the case study with its unit, definition and source file. Pass a fact id,
    or words such as "standalone share"; without an argument, the list of fact ids."""
    return catalogue.fact(id_or_words or None)


@server.tool()
def search_published(query: str = '', k: int = 10) -> object:
    """Named statements of published results that the proof relies on (for example the local Langlands
    correspondence, Casselman-Wallach, Chebotarev). With words: the statements that match, each with a title, a
    description, the authors when the name carries them, the area, and whether a theorem of the proof has exactly
    this statement. Without words: the counts. The titles and descriptions were written by a model."""
    return catalogue.published(query or None, min(max(k, 1), 25))


@server.tool()
def get_main_line(level: int = -1) -> dict:
    """The main line of the proof: what the main theorem cites, level by level. Returns the number of theorems
    per level and, for levels 0 to 6, each theorem with a title and a description written by a model. Pass a
    level to get that level only."""
    return catalogue.main_line(None if level < 0 else level)


@server.tool()
def list_tags(kind: str = 'object', k: int = 50) -> dict:
    """The tag vocabulary with the number of cards per tag. kind is object (base-library constants in the
    statement) or area (areas of the base library)."""
    return catalogue.tags(kind, min(max(k, 1), 500))


if __name__ == '__main__':
    server.run()
