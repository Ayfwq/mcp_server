import asyncio
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main() -> None:
    workspace = Path(__file__).resolve().parent
    python_exe = workspace / ".venv" / "Scripts" / "python.exe"

    server = StdioServerParameters(
        command=str(python_exe),
        args=[str(workspace / "main.py")],
        cwd=str(workspace),
    )

    async with stdio_client(server) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            init = await session.initialize()
            print(f"server: {init.serverInfo.name}")

            tools = await session.list_tools()
            print("tools:", [tool.name for tool in tools.tools])

            add_result = await session.call_tool("add", {"a": 5, "b": 3})
            print("add(5, 3):", add_result.content[0].text)

            resources = await session.list_resources()
            print("resources:", [str(resource.uri) for resource in resources.resources])

            templates = await session.list_resource_templates()
            print("resource templates:", [template.uriTemplate for template in templates.resourceTemplates])

            greeting = await session.read_resource("greeting://Alice")
            print("greeting://Alice:", greeting.contents[0].text)

            prompts = await session.list_prompts()
            print("prompts:", [prompt.name for prompt in prompts.prompts])

            prompt = await session.get_prompt("greet_user", {"name": "Bob", "style": "formal"})
            print("greet_user:", prompt.messages[0].content.text)


if __name__ == "__main__":
    asyncio.run(main())
