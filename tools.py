"""
tools.py
--------
All tool functions used by the agent live here.

Each function is decorated with @function_tool so the OpenAI Agent SDK
can automatically:
  1. Read its name, type hints, and docstring
  2. Turn it into a JSON schema the model understands
  3. Let the agent "call" it during a conversation

This file implements 4 of the "Common Tools" listed in the assignment:
  - Calculator Tool
  - Weather Tool
  - Search Tool
  - Database Tool (a tiny in-memory "orders" database)
"""

from agents import function_tool

# ---------------------------------------------------------------------------
# 1. Calculator Tool
# ---------------------------------------------------------------------------
@function_tool
def calculator(operation: str, a: float, b: float) -> str:
    """Perform a basic arithmetic calculation.

    Args:
        operation: One of "add", "subtract", "multiply", "divide".
        a: The first number.
        b: The second number.
    """
    if operation == "add":
        result = a + b
    elif operation == "subtract":
        result = a - b
    elif operation == "multiply":
        result = a * b
    elif operation == "divide":
        if b == 0:
            return "Error: cannot divide by zero."
        result = a / b
    else:
        return f"Error: unknown operation '{operation}'."
    return f"The result of {a} {operation} {b} is {result}"


# ---------------------------------------------------------------------------
# 2. Weather Tool (mocked — swap the body for a real API call, e.g. OpenWeather)
# ---------------------------------------------------------------------------
_FAKE_WEATHER_DB = {
    "lahore": {"condition": "Sunny", "temp_c": 38},
    "karachi": {"condition": "Humid", "temp_c": 34},
    "islamabad": {"condition": "Cloudy", "temp_c": 31},
    "london": {"condition": "Rainy", "temp_c": 18},
    "new york": {"condition": "Clear", "temp_c": 25},
}


@function_tool
def get_weather(city: str) -> str:
    """Get the current weather for a given city.

    Args:
        city: Name of the city, e.g. "Lahore" or "London".
    """
    data = _FAKE_WEATHER_DB.get(city.strip().lower())
    if not data:
        return f"Sorry, I don't have weather data for '{city}'."
    return f"The weather in {city.title()} is {data['condition']} with a temperature of {data['temp_c']}°C."


# ---------------------------------------------------------------------------
# 3. Search Tool (mocked — swap for a real web-search API, e.g. Bing/Google)
# ---------------------------------------------------------------------------
_FAKE_SEARCH_INDEX = {
    "openai agent sdk": "The OpenAI Agent SDK is a framework for building AI agents that can reason, plan, and call tools.",
    "tool calling": "Tool calling lets an LLM invoke external functions to fetch data or perform actions beyond text generation.",
    "python": "Python is a popular high-level programming language known for its readability.",
}


@function_tool
def web_search(query: str) -> str:
    """Search for information on a topic and return a short summary.

    Args:
        query: The search query text.
    """
    key = query.strip().lower()
    for k, v in _FAKE_SEARCH_INDEX.items():
        if k in key or key in k:
            return v
    return f"No indexed results found for '{query}'. (This is a mock search tool.)"


# ---------------------------------------------------------------------------
# 4. Database Tool (in-memory "orders" table)
# ---------------------------------------------------------------------------
_FAKE_ORDERS_DB = {
    "1001": {"item": "Wireless Mouse", "status": "Shipped"},
    "1002": {"item": "Mechanical Keyboard", "status": "Processing"},
    "1003": {"item": "USB-C Hub", "status": "Delivered"},
}


@function_tool
def check_order_status(order_id: str) -> str:
    """Look up the status of a customer order by its order ID.

    Args:
        order_id: The order ID to look up, e.g. "1001".
    """
    order = _FAKE_ORDERS_DB.get(order_id.strip())
    if not order:
        return f"No order found with ID {order_id}."
    return f"Order {order_id} ({order['item']}) is currently: {order['status']}."
