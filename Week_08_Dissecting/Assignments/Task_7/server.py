from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Simple Calculator")

@mcp.tool()
def add_numbers(a: float, b: float) -> float:
    """Add two numbers and return the result."""
    return a + b

if __name__ == "__main__":
    mcp.run(transport="stdio")
