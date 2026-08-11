from ollama import chat

print("Testing Ollama...")

response = chat(
    model="llama3.2:3b",
    messages=[
        {
            "role": "user",
            "content": "Explain Kubernetes CrashLoopBackOff in 5 lines."
        }
    ],
    options={
        "num_predict": 120,
        "temperature": 0.2
    }
)

print(response["message"]["content"])
