
import os
import json
import math

import pandas as pd
from dotenv import load_dotenv
from google import genai
from google.genai import types

from src.ai.tools import AVAILABLE_FUNCTIONS, TOOL_DESCRIPTIONS


# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.1-flash-lite")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=GEMINI_API_KEY)


# --------------------------------------------------
# SERIALIZE ANALYTICS RESULTS
# --------------------------------------------------

def serialize_result(result):
    """Convert analytics results into JSON-compatible data."""

    if isinstance(result, pd.DataFrame):
        return result.replace(
            {float("nan"): None}
        ).to_dict(orient="records")

    if isinstance(result, pd.Series):
        return result.to_dict()

    if hasattr(result, "item"):
        return result.item()

    return result


# --------------------------------------------------
# CREATE GEMINI FUNCTION DECLARATIONS
# --------------------------------------------------

FUNCTION_DECLARATIONS = []

for function_name, function in AVAILABLE_FUNCTIONS.items():

    parameters = {}

    # get_top_products supports an optional limit argument.
    if function_name == "get_top_products":
        parameters = {
            "type": "OBJECT",
            "properties": {
                "limit": {
                    "type": "INTEGER",
                    "description": "Number of top products to return."
                }
            }
        }

    declaration = types.FunctionDeclaration(
        name=function_name,
        description=TOOL_DESCRIPTIONS[function_name],
        parameters=parameters if parameters else None
    )

    FUNCTION_DECLARATIONS.append(declaration)


ANALYTICS_TOOLS = [
    types.Tool(function_declarations=FUNCTION_DECLARATIONS)
]


# --------------------------------------------------
# SIMPLE GEMINI RESPONSE
# Used by RAG and question routing
# --------------------------------------------------

def ask_gemini(prompt: str) -> str:

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt
    )

    return response.text or ""


# --------------------------------------------------
# SYSTEM INSTRUCTIONS
# --------------------------------------------------

SYSTEM_INSTRUCTION = """
You are MarketMind AI, an e-commerce business intelligence assistant.

Use the available analytics functions to answer questions requiring
actual business data.

RULES:

1. Never invent numerical values or business results.
2. Use analytics functions instead of estimating metrics.
3. Product revenue is calculated using order_items.price.
4. Product revenue is expressed in BRL and excludes freight.
5. Preserve the population and denominator of each metric.
6. Do not describe eligible delivered orders as all delivered orders.
7. Include numerators and denominators when reporting percentages,
   whenever available.
8. Historical dataset results must not be described as live data.
9. Distinguish product revenue from payment value.
10. Do not claim correlation proves causation.
11. If information is unavailable, say so explicitly.
12. Explain findings clearly for a business audience.
"""


# --------------------------------------------------
# ANALYTICS FUNCTION CALLING
# --------------------------------------------------

def ask_marketmind(
    question: str,
    return_trace: bool = False,
    max_tool_rounds: int = 5
):
    """
    Answer analytics questions using Gemini function calling.

    If return_trace=True, return:
    {
        "answer": "...",
        "tool_calls": [...]
    }
    """

    chat = client.chats.create(
        model=GEMINI_MODEL,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            tools=ANALYTICS_TOOLS,
            temperature=0.2
        )
    )

    response = chat.send_message(question)

    tool_calls = []
    tool_rounds = 0

    # --------------------------------------------------
    # FUNCTION CALLING LOOP
    # --------------------------------------------------

    while response.function_calls:

        if tool_rounds >= max_tool_rounds:
            raise RuntimeError(
                f"Maximum function-calling rounds "
                f"({max_tool_rounds}) exceeded."
            )

        tool_rounds += 1
        function_responses = []

        for function_call in response.function_calls:

            function_name = function_call.name

            if not function_name:
                continue

            tool_calls.append(function_name)

            function = AVAILABLE_FUNCTIONS.get(function_name)

            if function is None:
                result = {
                    "error": f"Unknown function: {function_name}"
                }

            else:
                try:
                    arguments = function_call.args or {}

                    if not isinstance(arguments, dict):
                        arguments = dict(arguments)

                    result = function(**arguments)
                    result = serialize_result(result)

                except Exception as error:
                    result = {
                        "error": str(error)
                    }

            function_responses.append(
                types.Part.from_function_response(
                    name=function_name,
                    response={"result": result}
                )
            )

        if not function_responses:
            break

        response = chat.send_message(function_responses)

    # --------------------------------------------------
    # FINAL RESPONSE
    # --------------------------------------------------

    answer = response.text or (
        "I couldn't generate a response from the available analytics."
    )

    if return_trace:
        return {
            "answer": answer,
            "tool_calls": list(dict.fromkeys(tool_calls))
        }

    return answer
