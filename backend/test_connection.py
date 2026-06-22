from llm_client import get_client, get_model

client = get_client()
model = get_model()

print("Connecting to Groq...")

response = client.chat.completions.create(
    model=model,
    messages=[
        {
            "role": "user",
            "content": "Reply with only one word: Hello"
        }
    ]
)

print("Connected Successfully!")
print(response.choices[0].message.content)