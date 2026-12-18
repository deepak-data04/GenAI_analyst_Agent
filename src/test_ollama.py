
import ollama

response = ollama.chat(
    model="llama3.2",
    messages=[
        {
            "role": "user",
            "content": "What is Data Analysis? Explain in 2 sentences."
        }
    ]
)

print("Llama 3.2 Response:")
print(response["message"]["content"])
