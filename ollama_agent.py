import asyncio
import ollama

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():

    # Start MCP connection
    server_params = StdioServerParameters(
        command="python",
        args=["weather_server.py"]
    )

    async with stdio_client(server_params) as streams:

        async with ClientSession(
            streams[0],
            streams[1]
        ) as session:

            await session.initialize()

            user_query = "What is the weather in Bangalore?"

            # Ask Ollama
            response = ollama.chat(
                model="qwen3-coder:30b",
                messages=[
                    {
                        "role": "user",
                        "content": user_query
                    }
                ]
            )

            print("\nLLM RESPONSE:\n")
            print(response["message"]["content"])

            # Simulate tool usage
            tool_result = await session.call_tool(
                "get_weather",
                arguments={"city": "Bangalore"}
            )

            print("\nMCP TOOL RESULT:\n")
            print(tool_result.content[0].text)


asyncio.run(main())