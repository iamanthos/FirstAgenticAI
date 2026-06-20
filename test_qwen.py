from openai import OpenAI

client = OpenAI(
    base_url="http://127.0.0.1:8080/v1",
    api_key="dummy"
)

response = client.chat.completions.create(
    model="qwen3",
    messages=[
        {
            "role": "user",
            "content": "What is Agentic AI?"
        }
    ],
    max_tokens=500
)

print(response.choices[0].message.content)
print(response.usage)