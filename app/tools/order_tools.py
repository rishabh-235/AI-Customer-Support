from langchain.tools import tool # @tool converts a python function into a LangChain tool.

ORDERS = {
    "ORD1024": {
        "status": "shipped",
        "expected_delivery": "2026-12-30",
        "tracking_id": "TRK98765"
    },
    "ORD1025": {
        "status": "processing",
        "expected_delivery": "2027-01-02",
        "tracking_id": None
    }
}

# The function's name becomes its tool name.
# Its docstring helps the LLM understand when to use it.
# Its type hints describe its input schema.
@tool
def get_order_status(order_id: str) -> str:
    """
    Retrieve the current status, expected delivery date, and tracking ID of an order using its order ID.

    Args:
        order_id: The ID of the order for which information is required.
    """
    order = ORDERS.get(order_id)

    if not order:
        return f"No order found with ID {order_id}"
    
    return (
        f"Order ID: {order_id}\n"
        f"Status: {order['status']}\n"
        f"Expected delivery: {order['expected_delivery']}\n"
        f"Tracking ID: {order['tracking_id']}"
    )
