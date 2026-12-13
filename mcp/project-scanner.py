from mcp.server.fastmcp import FastMCP
from core import scan

server = FastMCP("Roblox Project Scanner")

@server.tool()
def scan_project() -> dict:
    """Inventário de extensões e quantidade de arquivos."""
    return scan()

if __name__ == "__main__":
    server.run(transport="stdio")
