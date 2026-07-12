"""
main.py
-------
Entry point for the "Tool Calling" assignment.

This builds a single AI agent equipped with four tools:
    calculator, get_weather, web_search, check_order_status

By default it runs on Google's Gemini models (free tier available) using
Gemini's OpenAI-compatible endpoint, so no OpenAI API key is required.
Set USE_GEMINI = False below to use a real OpenAI key instead.

Run:
    export GEMINI_API_KEY="AI..."      (or put it in a .env file)
    python main.py

The Runner.run_sync() call sends a message to the agent. The agent decides
on its own whether it needs a tool, which tool to call, calls it, reads the
result, and produces a final natural-language answer — exactly the 6-step
workflow described in the assignment:

    User Request -> Agent -> Tool Selection -> Execute Tool
                  -> Tool Result -> Final Response
"""

import os
import time
from dotenv import load_dotenv
from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel

from tools import calculator, get_weather, web_search, check_order_status

load_dotenv()  # loads keys from a .env file if present

# ---------------------------------------------------------------------------
# Choose which provider powers the agent
# ---------------------------------------------------------------------------
USE_GEMINI = True  # set to False to use OPENAI_API_KEY instead

if USE_GEMINI:
    gemini_key = os.getenv("GEMINI_API_KEY")
    if not gemini_key:
        raise SystemExit(
            "GEMINI_API_KEY is not set.\n"
            "Get a free key at https://aistudio.google.com/apikey then set it with:\n"
            "  export GEMINI_API_KEY='your-key-here'\n"
            "or create a .env file with:  GEMINI_API_KEY=your-key-here"
        )

    # Gemini exposes an OpenAI-compatible endpoint, so the Agent SDK
    # (which is built around the OpenAI client interface) can talk to it
    # by simply pointing base_url at Google's servers with the Gemini key.
    gemini_client = AsyncOpenAI(
        api_key=gemini_key,
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    )
    MODEL = OpenAIChatCompletionsModel(
        # Current GA lite model, available to new accounts. If this ever
        # 404s as "no longer available", check https://ai.google.dev/gemini-api/docs/models
        # for the current recommended model and swap the string below
        # (e.g. "gemini-2.5-flash" or "gemini-3.5-flash" also work with tool calling).
        model="gemini-3.1-flash-lite",
        openai_client=gemini_client,
    )
else:
    if not os.getenv("OPENAI_API_KEY"):
        raise SystemExit(
            "OPENAI_API_KEY is not set.\n"
            "Set it with:  export OPENAI_API_KEY='your-key-here'\n"
            "or create a .env file with:  OPENAI_API_KEY=your-key-here"
        )
    MODEL = "gpt-4o-mini"

# ---------------------------------------------------------------------------
# Build the agent
# ---------------------------------------------------------------------------
agent = Agent(
    name="Multi-Tool Assistant",
    instructions=(
        "You are a helpful assistant. Use the calculator tool for any math. "
        "Use the get_weather tool for weather questions. "
        "Use the web_search tool for general knowledge questions. "
        "Use the check_order_status tool when the user asks about an order. "
        "Always explain the final answer in plain, friendly language."
    ),
    tools=[calculator, get_weather, web_search, check_order_status],
    model=MODEL,
)


def ask(question: str) -> None:
    """Send one question to the agent and print the final answer.

    Includes a simple retry with backoff so a free-tier 429 rate-limit
    error (common on Gemini's free tier: only a few requests per minute)
    doesn't crash the whole script.
    """
    for attempt in range(3):
        try:
            result = Runner.run_sync(agent, question)
            print(f"Agent: {result.final_output}")
            return
        except Exception as e:
            if "429" in str(e) or "RESOURCE_EXHAUSTED" in str(e):
                wait = 20 * (attempt + 1)
                print(f"  (rate limited, waiting {wait}s before retrying...)")
                time.sleep(wait)
            elif "404" in str(e) or "NOT_FOUND" in str(e):
                print(
                    "  Model not available for this account. Open main.py and change the "
                    "`model=` string (see the comment above MODEL) to a currently supported "
                    "Gemini model, e.g. 'gemini-2.5-flash'."
                )
                return
            else:
                raise
    print("Agent: Sorry, still rate-limited after retries. Try again in a minute.")


if __name__ == "__main__":
    print("=" * 50)
    print("Multi-Tool AI Agent (calculator, weather, search, orders)")
    print("=" * 50)
    print("Type your question below. Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break
        ask(user_input)
