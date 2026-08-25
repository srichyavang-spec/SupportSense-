from support_logic import analyze_customer_message


message = (
    "My laptop was supposed to arrive three days ago "
    "and I am really frustrated."
)

result = analyze_customer_message(message)

print("Intent:", result.intent)
print("Sentiment:", result.sentiment)
print("Recommended Action:", result.recommended_action)
print("Response:", result.response)