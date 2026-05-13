import argparse
import logging

from mcp.server.fastmcp import FastMCP


logger = logging.getLogger("demo_mcp")

# Create an MCP server
mcp = FastMCP("Demo", json_response=True, host="127.0.0.1", port=8000, log_level="INFO")


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    logger.info("MCP add tool called: a=%s, b=%s", a, b)
    return a + b


# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


# Add a prompt
@mcp.prompt()
def greet_user(name: str, style: str = "friendly") -> str:
    """Generate a greeting prompt"""
    styles = {
        "friendly": "Please write a warm, friendly greeting",
        "formal": "Please write a formal, professional greeting",
        "casual": "Please write a casual, relaxed greeting",
    }

    return f"{styles.get(style, styles['friendly'])} for someone named {name}."


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--transport",
        choices=["stdio", "streamable-http"],
        default="stdio",
        help="Transport to run. Use streamable-http when connecting by URL.",
    )
    args = parser.parse_args()

    mcp.run(transport=args.transport)
