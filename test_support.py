from support_logic import (
    analyze_customer_message,
    rule_based_analyze,
)


message = (
    "My laptop was supposed to arrive three days ago "
    "and I am really frustrated."
)


print("=" * 50)
print("AI ANALYSIS")
print("=" * 50)

ai_result = analyze_customer_message(message)

print("Intent:", ai_result.intent)
print("Sentiment:", ai_result.sentiment)
print("Recommended Action:", ai_result.recommended_action)
print("Response:", ai_result.response)


print("\n" + "=" * 50)
print("RULE-BASED ANALYSIS")
print("=" * 50)

rule_result = rule_based_analyze(message)

print("Intent:", rule_result["intent"])
print("Recommended Action:", rule_result["recommended_action"])