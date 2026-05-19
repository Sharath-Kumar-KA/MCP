import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():

    server_params = StdioServerParameters(
        command="python",
        args=["weather_server.py"]
    )

    async with stdio_client(server_params) as streams:

        async with ClientSession(
            streams[0],
            streams[1]
        ) as session:

            # Initialize connection
            await session.initialize()

            # List tools
            tools = await session.list_tools()

            print("\nAVAILABLE TOOLS:\n")

            for tool in tools.tools:
                print(f"- {tool.name}")
                print(f"  Description: {tool.description}")
                print()

            # Call tool
            result = await session.call_tool(
                "get_weather",
                arguments={"city": "Bangalore"}
            )

            print("\nTOOL RESULT:\n")
            print(result.content[0].text)


asyncio.run(main())