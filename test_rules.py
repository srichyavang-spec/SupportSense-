from support_logic import rule_based_analyze


message = (
    "The headphones I ordered have been missing "
    "for a week and I want my money back."
)


result = rule_based_analyze(message)

print("Rule-Based Result")
print("Intent:", result["intent"])
print("Recommended Action:", result["recommended_action"])