# Explainable AI Reasoning Engine

class ExplainableAI:
    def __init__(self):
        self.rules = []
        self.reasoning_trace = []

    def add_rule(self, condition, conclusion, explanation):
        self.rules.append({
            "condition": condition,
            "conclusion": conclusion,
            "explanation": explanation
        })

    def infer(self, facts):
        self.reasoning_trace.clear()
        conclusions = []

        print("\nAvailable Facts:", facts)

        for rule in self.rules:
            if rule["condition"](facts):
                conclusions.append(rule["conclusion"])

                self.reasoning_trace.append(
                    f"Rule Applied: {rule['explanation']} "
                    f"→ Conclusion: {rule['conclusion']}"
                )

        return conclusions

    def explain(self):
        print("\n===== REASONING TRACE =====")

        if not self.reasoning_trace:
            print("No rules were triggered.")
        else:
            for step_no, step in enumerate(self.reasoning_trace, start=1):
                print(f"Step {step_no}: {step}")

        print("===========================\n")


# Create AI Engine
ai = ExplainableAI()

# Add Rules
ai.add_rule(
    lambda facts: facts.get("temperature") > 38,
    "Fever Detected",
    "Temperature is greater than 38°C"
)

ai.add_rule(
    lambda facts: facts.get("temperature") > 38 and facts.get("cough"),
    "Possible Flu",
    "Patient has fever and cough"
)

ai.add_rule(
    lambda facts: facts.get("temperature") > 38 and facts.get("cough") and facts.get("body_pain"),
    "High Probability of Viral Infection",
    "Patient has fever, cough, and body pain"
)

ai.add_rule(
    lambda facts: facts.get("temperature") <= 38,
    "Normal Temperature",
    "Temperature is within normal range"
)

# Sample Input Facts
patient_data = {
    "temperature": 39,
    "cough": True,
    "body_pain": True
}

# Run Inference
results = ai.infer(patient_data)

# Display Conclusions
print("\n===== FINAL CONCLUSIONS =====")
for result in results:
    print("•", result)

# Display Explanation
ai.explain()