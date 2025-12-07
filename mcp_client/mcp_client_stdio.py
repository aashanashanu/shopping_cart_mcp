import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():
    # Define server parameters for stdio connection
    server_params =  StdioServerParameters(
        command="python",
        args=["mcp_server.py"]
    )


    # Start the stdio client and get the read/write streams for communication
    async with stdio_client(server_params) as (read, write):
        # Create a client session using the communication streams
        async with ClientSession(read, write) as session:
            # Initialize the connection
            await session.initialize()

            # Client-Server interactions go here...
            # List all tools the server provides
            tools_response = await session.list_tools()
            print("Available tools:")
            for tool in tools_response.tools:
                print(f" - {tool.name}: {tool.description}")

            # List all resources
            resources_response = await session.list_resources()
            print("\nAvailable resources:")
            for res in resources_response.resources:
                print(f" - {res.uri}: {res.description}")

            # Introspect prompts
            prompts_response = await session.list_prompts()
            print("\nAvailable prompts:")
            for p in prompts_response.prompts:
                print(f" - {p.name}: {p.description}")

            # Call the 'add' tool with arguments a=5 and b=3
            result_tool = await session.call_tool("add", {"a": 5, "b": 3})
            print(f"Result of add tool: {result_tool.content[0].text}")

            # Fetch the greeting resource
            result_resource = await session.read_resource("resource://greeting")
            print("Greeting resource:", result_resource.contents[0].text)

            # Fetch and display the formatted prompt for a topic
            topic = "machine learning"
            result_prompt = await session.get_prompt("ask_about_topic", {"topic": topic})
            print(f"Prompt for topic '{topic}': {result_prompt.messages[0].content.text}")

if __name__ == "__main__":
    asyncio.run(main())