import asyncio
from agents.mcp import MCPServerStdio

async def main():
    # Define how to start your MCP server as a subprocess
    server_params = {
        "command": "python",
        "args": ["mcp_server.py"]
    }

    # Create a connection to the MCP server using stdio
    async with MCPServerStdio(params=server_params,
        cache_tools_list=True  # Cache the tools list to avoid re-fetching it
    ) as mcp_server:
        # Your agent code goes here...
        agent = Agent(
            name="Shopping Assistant",
            instructions="You are an assistant that uses shopping list tools to help manage a shopping list.",
            model="gpt-4.1",
            mcp_servers=[mcp_server]  # List of MCP servers available
        )

        # Run the agent with a query
        result = await Runner.run(agent, "Give me my shopping list")
        
        # Print the final output
        print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())

# Manually clear the cached tool list if tools have changed
# mcp_server.invalidate_tools_cache()