from openai import OpenAI
import os

client = OpenAI(
    api_key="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",
    base_url="https://api.groq.com/openai/v1"
)

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "user", "content": "Explain why fast inference matters?"}
    ],
    max_tokens=200
)

print(response.choices[0].message.content)
