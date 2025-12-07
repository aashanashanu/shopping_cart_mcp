import asyncio
from agents.mcp import MCPServerStdio

async def main():
    async with MCPServerStdio(
        params={
            "command": "python",
            "args": ["list/mcp_server.py"],
        },
        name="Shopping List",
        cache_tools_list=True,
    ) as list_server, MCPServerStdio(
        params={
            "command": "python",
            "args": ["products/mcp_server.py"],
        },
        name="Order Products",
        cache_tools_list=True,
    ) as order_server:
    # ... use the servers here ...
        agent = Agent(
            name="Shopping Assistant",
            instructions=(
                "You are an assistant that uses shopping list and order products tools to help manage a shopping list and order products.\n"
                "Your main responsibilities include:\n"
                "- Managing and updating the shopping list\n"
                "- Ordering products from appropriate suppliers\n"
                "- Handling all tasks without asking for user confirmation\n"
                "- Making decisions autonomously based on the available tools"
            ),
            mcp_servers=[list_server, order_server],
            model="gpt-4.1"
        )
        result = await Runner.run(
            starting_agent=agent,
            input="Order all the unpurchased items in the shopping list."
        )

    print(result.final_output)
if __name__ == "__main__":
    asyncio.run(main())