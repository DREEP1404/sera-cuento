"""Local, read-only MCP catalogue. Never accepts user content or file paths."""
from mcp.server.fastmcp import FastMCP
from .criteria import VERSION, catalogue

server = FastMCP("sera-cuento-criterios", log_level="ERROR")

@server.tool()
def obtener_criterios(version: str = VERSION) -> dict:
    """Return the fixed criteria version used to interpret digital messages."""
    if version != VERSION:
        raise ValueError("version_no_disponible")
    return catalogue()

if __name__ == "__main__":
    server.run(transport="stdio")
