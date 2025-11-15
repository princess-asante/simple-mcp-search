from mcp.server.fastmcp import FastMCP

# Create an MCP server
mcp = FastMCP("Search Server")

# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b


# ADD THIS - Actually run the server
if __name__ == "__main__":
    mcp.run()