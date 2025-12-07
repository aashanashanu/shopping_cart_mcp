class ShoppingListService:
    """Manages a collection of shopping items with basic operations."""
    
    def __init__(self):
        # Initialize the shopping list with some default items
        self.items = [
            {"id": str(uuid.uuid4()), "name": "Milk", "quantity": 2, "purchased": True},
            # ... more items ...
        ]
    
    def get_items(self, purchased=None):
        """Get all items, optionally filtered by completion status."""
        # ... implementation ...
    
    def add_item(self, name, quantity):
        """Add a new item to the shopping list and return its ID."""
        # ... implementation ...
    
    def remove_item(self, item_id):
        """Remove an item from the shopping list by its ID."""
        # ... implementation ...
    
    def set_purchased(self, item_id, purchased=True):
        """Mark an item as purchased or not purchased by its ID."""
        # ... implementation ...