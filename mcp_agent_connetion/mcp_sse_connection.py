import asyncio
from agents.mcp import MCPServerSse

async def main():
    # Specify the URL where your MCP server is running
    server_params = {"url": "http://localhost:3000/sse"}
    
    queries = [
        "Show me the whole list",
        "Add 2 bananas",
        "Mark milk as purchased"
    ]
    
    async with MCPServerSse(
        params=server_params,
        cache_tools_list=True  # Enable tool list caching
    ) as mcp_server:
        
        agent = Agent(
            name="Shopping Assistant",
            instructions="You are an assistant that uses shopping list tools to help manage a shopping list.",
            mcp_servers=[mcp_server],
            model="gpt-4.1"
        )
        
        conversation_history = []

        for query in queries:
            print(f"Query: {query}")
            conversation_history.append({"role": "user", "content": query})
            
            result = await Runner.run(
                starting_agent=agent,
                input=conversation_history
            )
            
            print(f"Assistant: {result.final_output}\n")
            conversation_history = result.to_input_list()


if __name__ == "__main__":
    asyncio.run(main())