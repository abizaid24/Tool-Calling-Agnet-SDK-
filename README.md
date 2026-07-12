# AI Agent with Tool Calling — OpenAI Agent SDK

A working implementation of the assignment **"Building an AI Agent with Tool
Calling Using OpenAI Agent SDK."** The agent can call four tools —
calculator, weather, web search, and an order-status database lookup — and
decides on its own which one to use for a given user request.

## Project Structure

```
agent_project/
├── tools.py          # 4 tools: calculator, get_weather, web_search, check_order_status
├── main.py            # Real agent built with the OpenAI Agent SDK (needs an API key)
├── demo_offline.py     # Runs the same 6-step workflow with NO API key needed
├── requirements.txt
└── README.md
```

## How Tool Calling Works Here (the 6 steps)

1. **User Request** — e.g. "What is 25 multiplied by 18?"
2. **Agent analyzes** the request using the LLM
3. **Agent selects** the right tool (`calculator`, `get_weather`, `web_search`, or `check_order_status`)
4. **Tool executes** the task in Python
5. **Tool returns** the result to the agent
6. **Agent generates** the final, natural-language response

## Setup

```bash
pip install -r requirements.txt
```

## Option A — Run the real agent for FREE using your Gemini API key

The `openai-agents` SDK is built around the OpenAI client interface, but
Google's Gemini API exposes an **OpenAI-compatible endpoint**, so you can
point the SDK at Gemini instead of OpenAI and use your free Gemini key —
no OpenAI billing needed.

1. Get a free key at https://aistudio.google.com/apikey
2. Set it as an environment variable (or put it in a `.env` file):
   ```bash
   export GEMINI_API_KEY="AIza..."
   ```
3. Run:
   ```bash
   python main.py
   ```

`main.py` already has `USE_GEMINI = True` at the top, and wires the agent
to Gemini like this:

```python
from agents import Agent, AsyncOpenAI, OpenAIChatCompletionsModel

gemini_client = AsyncOpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

model = OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client=gemini_client,
)

agent = Agent(
    name="Multi-Tool Assistant",
    instructions="Use the calculator tool whenever mathematical calculations are required...",
    tools=[calculator, get_weather, web_search, check_order_status],
    model=model,
)
```

Everything else — tool definitions, `Runner.run_sync()`, the tool-calling
workflow — is exactly the same as with OpenAI; only the `model=` wiring
changes. Gemini 2.5 Flash fully supports function/tool calling, so the
agent will still analyze the request, pick a tool, call it, and reply.

It then runs 4 example questions (one per tool) followed by an interactive
chat loop.

### Option A2 — Use OpenAI instead

If you'd rather use a real OpenAI key, open `main.py` and set:
```python
USE_GEMINI = False
```
then:
```bash
export OPENAI_API_KEY="sk-..."
python main.py
```

## Option B — Run the offline demo (no API key at all required)

If you just want to see and test the tool-selection logic without spending
API credits, run:

```bash
python demo_offline.py
```

Sample output:

```
1. User Request      : What is 25 multiplied by 18?
2. Agent analyzes request...
3. Tool Selected     : calculator  (args: {'operation': 'multiply', 'a': 25.0, 'b': 18.0})
4-5. Tool Result     : The result of 25.0 multiply 18.0 is 450.0
6. Final Response    : Agent: The result of 25.0 multiply 18.0 is 450.0
```

This mirrors the architecture diagram from the assignment:

```
User Request → Agent → Tool Selection → Execute Tool → Tool Result → Final Response
```

## Tools Implemented

| Tool                | Purpose                                    | Example trigger                     |
|----------------------|---------------------------------------------|---------------------------------------|
| `calculator`         | Add / subtract / multiply / divide          | "What is 25 × 18?"                    |
| `get_weather`        | Look up weather for a city (mock data)      | "What's the weather in Lahore?"       |
| `web_search`         | Return a short summary for a topic (mock)   | "What is tool calling?"               |
| `check_order_status` | Look up an order in a mock database         | "Check the status of order 1002"      |

The weather, search, and database tools use small in-memory mock data so the
project runs without needing external API keys beyond OpenAI's. To make them
real, replace the function bodies in `tools.py` with actual API calls (e.g.
OpenWeatherMap for weather, a search API like Bing/Serper for search, or a
real SQL/NoSQL query for the database tool) — the `@function_tool` decorator
and agent wiring stay exactly the same.

## Extending the Project

To add a new tool:

```python
@function_tool
def send_email(to: str, subject: str, body: str) -> str:
    """Send an email to a recipient."""
    # your email-sending logic here
    return f"Email sent to {to}"
```

Then add it to the agent's `tools=[...]` list in `main.py`. No other changes
are needed — the SDK automatically exposes it to the model.

## Learning Outcomes Covered

- ✅ Understanding the OpenAI Agent SDK (`Agent`, `Runner`, `function_tool`)
- ✅ Explaining Tool Calling (see the 6-step workflow above)
- ✅ Creating simple function tools (`tools.py`)
- ✅ Integrating tools with an AI agent (`main.py`)
- ✅ Building a basic AI automation workflow (multi-tool routing)
- ✅ Applying tool calling to real-world scenarios (weather, search, orders, math)
