from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:8088/v1",
    api_key="not-needed",
)

response = client.chat.completions.create(
    model="gemma-3-4b",
    messages=[{"role": "user", "content": "What is Kubernetes?"}],
)

print(response.choices[0].message.content)