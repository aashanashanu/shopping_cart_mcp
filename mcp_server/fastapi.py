import uvicorn
from fastapi.fastapi import FastAPI
from shopping_list import ShoppingListService
from mcp_server import mcp  # Import the MCP server with the shopping list tools
from starlette.middleware import Middleware
from auth import ApiKeyMiddleware  # Import the created middleware

# Create the FastAPI app
# Create the FastAPI app and add middleware
app = FastAPI(
    middleware=[Middleware(ApiKeyMiddleware)]
)

# Create a shopping list service instance
shopping_list = ShoppingListService()

# Regular FastAPI route for getting all shopping list items
@app.get("/items/")
async def get_all_items():
    """Get all shopping list items."""
    return shopping_list.get_items()

# Mount the MCP SSE app at '/'
app.mount('/', mcp.sse_app())
# Mount the MCP SSE app at '/mcp'
#app.mount('/mcp', mcp.sse_app())

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=3000,
        reload=True
    )