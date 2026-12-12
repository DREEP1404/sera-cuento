"""Local, read-only MCP catalogue. Criteria and offline URL structure; never navigates or accepts file paths."""
from mcp.server.fastmcp import FastMCP
from .criteria import VERSION, catalogue
from .link_structure import LINK_VERSION, review_structure

server = FastMCP("sera-cuento-criterios", log_level="ERROR")

@server.tool()
def obtener_criterios(version: str = VERSION) -> dict:
    """Return the fixed criteria version used to interpret digital messages."""
    if version != VERSION:
        raise ValueError("version_no_disponible")
    return catalogue()

@server.tool()
def revisar_estructura_enlace(direccion: str, entidad: str = 'otra', version: str = LINK_VERSION) -> dict:
    """Separate a confirmed URL and compare its host to documented domains, offline."""
    return review_structure(direccion, entidad, version)

if __name__ == "__main__":
    server.run(transport="stdio")
