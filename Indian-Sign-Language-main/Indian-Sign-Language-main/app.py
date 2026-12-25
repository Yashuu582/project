
from ollama import chat

prompts = [
    "Explain Newton's laws.",
    "Explain Newton's Second Law with a real-life example suitable for first-year engineering students."
]

for p in prompts:
    print("=" * 80)
    print("PROMPT:", p)

    response = chat(
        model="llama3.2",
        messages=[
            {"role": "user", "content": p}
        ],
        options={"temperature": 0.2}
    )

    print(response["message"]["content"])
