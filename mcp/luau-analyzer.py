from mcp.server.fastmcp import FastMCP
from core import analyze

server = FastMCP("Luau Code Analyzer")

@server.tool()
def analyze_project() -> dict:
    """Triagem heurística de scripts Luau; não substitui um parser ou linter."""
    return analyze()

if __name__ == "__main__":
    server.run(transport="stdio")
