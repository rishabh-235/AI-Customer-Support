import json
from pathlib import Path

from langchain.tools import tool # @tool converts a python function into a LangChain tool.

ORDERS = json.loads(
    (
        Path(__file__).resolve().parents[2] # parents[2] takes you from order_tools.py to the project root.
        / "data" 
        / "sample_orders" 
        / "orders.json"
    ).read_text(encoding="utf-8")
)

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

@tool
def get_order_details(order_id: str) -> str:
    """
    Retrieve the itemized products, quantities, total price, and shipping address for an order.

    Args:
        order_id: The ID of the order for which information is required.
    """
    order = ORDERS.get(order_id)

    if not order:
        return f"No order found with ID {order_id}"
    
    address = order["shipping_address"]

    return (
            f"Order ID: {order_id}\n"
            f"Products: {order['items']}\n"
            f"Total Price: {order['total_price']}\n"
            f"Shipping Address: "
            f"{address['street']}, "
            f"{address['city']}, "
            f"{address['state']}, "
            f"{address['country']}, "
            f"{address['postal_code']}"
        )