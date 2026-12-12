"""Criteria and confirmed reputation lookup; never navigates submitted URLs."""
from mcp.server.fastmcp import FastMCP
from .criteria import VERSION, catalogue
from .link_reputation import VERSION as LINK_VERSION, review_reputation

server = FastMCP("sera-cuento-criterios", log_level="ERROR")

@server.tool()
def obtener_criterios(version: str = VERSION) -> dict:
    """Return the fixed criteria version used to interpret digital messages."""
    if version != VERSION:
        raise ValueError("version_no_disponible")
    return catalogue()

@server.tool()
def revisar_reputacion_enlace(direccion: str, version: str = LINK_VERSION) -> dict:
    """Check known-threat reports through Google Safe Browsing, never open the target."""
    return review_reputation(direccion, version)

if __name__ == "__main__":
    server.run(transport="stdio")
