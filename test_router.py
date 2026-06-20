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
            "content": "Reply with exactly one word: calculator. Nothing else."
        }
    ],
    max_tokens=50
)

print("CONTENT:")
print(repr(response.choices[0].message.content))

print("\nFINISH:")
print(response.choices[0].finish_reason)

print("\nUSAGE:")
print(response.usage)