from google import genai
from google.genai import types
from dotenv import load_dotenv

from pydantic import BaseModel
from typing import Literal


load_dotenv()

client = genai.Client()


class SupportAnalysis(BaseModel):
    intent: Literal[
        "Delivery Issue",
        "Refund Request",
        "Product Issue",
        "Payment Issue",
        "Order Cancellation",
        "General Inquiry",
    ]

    sentiment: Literal[
        "Positive",
        "Neutral",
        "Negative",
    ]

    recommended_action: Literal[
        "Track Order",
        "Process Refund",
        "Contact Support",
        "Troubleshoot Product",
        "Cancel Order",
        "Provide Information",
    ]

    response: str


def analyze_customer_message(message: str) -> SupportAnalysis:

    prompt = f"""
Analyze this customer support message.

Customer message:
{message}

Identify:
- the customer's intent
- their sentiment
- the most appropriate recommended action
- a polite and concise customer-support response

Use the categories defined by the response schema.
Do not invent new categories.
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=SupportAnalysis,
            automatic_function_calling=types.AutomaticFunctionCallingConfig(
                disable=True
            ),
        ),
    )

    return response.parsed