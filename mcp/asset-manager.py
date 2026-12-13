from mcp.server.fastmcp import FastMCP
from core import assets

server = FastMCP("Roblox Asset Manager")

@server.tool()
def assets_project() -> dict:
    """Catálogo de assets locais com tipo e tamanho."""
    return assets()

if __name__ == "__main__":
    server.run(transport="stdio")
