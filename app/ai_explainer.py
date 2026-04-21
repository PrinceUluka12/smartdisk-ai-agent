from config import USE_AI, OPENAI_API_KEY

class AIExplainer:
    def __init__(self):
        self.enabled = USE_AI

        if self.enabled:
            from openai import OpenAI
            self.client = OpenAI(api_key=OPENAI_API_KEY)

    def explain(self, data):
        if not self.enabled:
            return "AI disabled. Set OPENAI_API_KEY to enable insights."

        summary = "\n".join([f"{p} -> {s} bytes" for p, s in data])

        prompt = f"""
You are a senior system optimization expert.

Analyze disk usage data and explain:
1. What is taking the most space
2. What is likely safe to delete
3. What is critical system data

DATA:
{summary}
"""

        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content