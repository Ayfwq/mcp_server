import asyncio

from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client


async def main() -> None:
    async with streamable_http_client("http://127.0.0.1:8000/mcp") as (
        read_stream,
        write_stream,
        _get_session_id,
    ):
        async with ClientSession(read_stream, write_stream) as session:
            init = await session.initialize()
            print(f"server: {init.serverInfo.name}")

            tools = await session.list_tools()
            print("tools:", [tool.name for tool in tools.tools])

            result = await session.call_tool("add", {"a": 123, "b": 456})
            print("add(123, 456):", result.content[0].text)


if __name__ == "__main__":
    asyncio.run(main())
