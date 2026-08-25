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

Use only the categories defined by the response schema.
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


def rule_based_analyze(message: str):
    """
    Simple rule-based system using fixed keyword rules.
    This is intentionally separate from the AI system so we
    can demonstrate the difference between automation and AI.
    """

    text = message.lower()

    if "refund" in text or "money back" in text:
        intent = "Refund Request"
        action = "Process Refund"

    elif "cancel" in text or "cancellation" in text:
        intent = "Order Cancellation"
        action = "Cancel Order"

    elif "payment" in text or "charged" in text or "card" in text:
        intent = "Payment Issue"
        action = "Contact Support"

    elif "broken" in text or "damaged" in text or "not working" in text:
        intent = "Product Issue"
        action = "Troubleshoot Product"

    elif "delivery" in text or "package" in text or "order" in text:
        intent = "Delivery Issue"
        action = "Track Order"

    else:
        intent = "General Inquiry"
        action = "Provide Information"

    return {
        "intent": intent,
        "recommended_action": action,
    }