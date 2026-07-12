"""
demo_offline.py
----------------
This script needs NO API key. It simulates the exact 6-step tool-calling
workflow from the assignment using a tiny rule-based "agent brain" so you
can see and test the mechanics before spending API credits with main.py.

    1. User sends a request
    2. Agent analyzes the request
    3. Agent selects the appropriate tool
    4. Tool executes the task
    5. Tool returns the result
    6. Agent generates the final response

Run:
    python demo_offline.py
"""

import re
from tools import calculator, get_weather, web_search, check_order_status


def route(user_request: str) -> tuple[str, dict]:
    """Very small rule-based stand-in for the LLM's tool-selection step."""
    text = user_request.lower()

    math_match = re.search(r"(-?\d+(?:\.\d+)?)\s*(x|\*|times|multiplied by|\+|plus|-|minus|/|divided by)\s*(-?\d+(?:\.\d+)?)", text)
    if math_match:
        a, op, b = math_match.groups()
        op_map = {"x": "multiply", "*": "multiply", "times": "multiply", "multiplied by": "multiply",
                  "+": "add", "plus": "add", "-": "subtract", "minus": "subtract",
                  "/": "divide", "divided by": "divide"}
        return "calculator", {"operation": op_map[op], "a": float(a), "b": float(b)}

    if "weather" in text:
        city_match = re.search(r"in ([a-zA-Z ]+)", text)
        city = city_match.group(1).strip() if city_match else "Lahore"
        return "get_weather", {"city": city}

    order_match = re.search(r"order\s*(\d+)", text)
    if order_match:
        return "check_order_status", {"order_id": order_match.group(1)}

    return "web_search", {"query": user_request}


TOOLS = {
    "calculator": calculator,
    "get_weather": get_weather,
    "check_order_status": check_order_status,
    "web_search": web_search,
}


def run_agent(user_request: str) -> str:
    print(f"\n1. User Request      : {user_request}")
    print( "2. Agent analyzes request...")

    tool_name, args = route(user_request)
    print(f"3. Tool Selected     : {tool_name}  (args: {args})")

    # function_tool-wrapped functions are async under the hood in the real
    # SDK; here we call the plain underlying logic directly for a simple
    # synchronous, no-API-key demo.
    result = _call_plain(tool_name, args)

    print(f"4-5. Tool Result     : {result}")
    final = f"Agent: {result}"
    print(f"6. Final Response    : {final}")
    return final


def _call_plain(tool_name: str, args: dict) -> str:
    """Call the original (undecorated) tool logic directly for this demo."""
    if tool_name == "calculator":
        op, a, b = args["operation"], args["a"], args["b"]
        table = {"add": a + b, "subtract": a - b, "multiply": a * b,
                  "divide": (a / b if b != 0 else "undefined (divide by zero)")}
        return f"The result of {a} {op} {b} is {table[op]}"
    if tool_name == "get_weather":
        from tools import _FAKE_WEATHER_DB
        data = _FAKE_WEATHER_DB.get(args["city"].strip().lower())
        if not data:
            return f"Sorry, I don't have weather data for '{args['city']}'."
        return f"The weather in {args['city'].title()} is {data['condition']} with a temperature of {data['temp_c']}°C."
    if tool_name == "check_order_status":
        from tools import _FAKE_ORDERS_DB
        order = _FAKE_ORDERS_DB.get(args["order_id"])
        if not order:
            return f"No order found with ID {args['order_id']}."
        return f"Order {args['order_id']} ({order['item']}) is currently: {order['status']}."
    if tool_name == "web_search":
        from tools import _FAKE_SEARCH_INDEX
        key = args["query"].strip().lower()
        for k, v in _FAKE_SEARCH_INDEX.items():
            if k in key or key in k:
                return v
        return f"No indexed results found for '{args['query']}'. (This is a mock search tool.)"
    return "Unknown tool."


if __name__ == "__main__":
    examples = [
        "What is 25 multiplied by 18?",
        "What is the weather like in Lahore?",
        "Tell me about tool calling",
        "Can you check order 1002 for me?",
    ]
    for q in examples:
        run_agent(q)
