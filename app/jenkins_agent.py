from ollama import chat

MODEL = "llama3.2:3b"

log_file = input("Path to Jenkins log file: ").strip()

with open(log_file, "r") as f:
    logs = f.read()

if len(logs) > 10000:
    logs = logs[-10000:]

prompt = f"""
You are a Jenkins troubleshooting expert.

Analyze this Jenkins pipeline log.

Logs:
{logs}

Provide:

1. Failed stage
2. Root cause
3. Evidence
4. Suggested fix
5. Verification steps
6. Risk level
"""

response = chat(
    model=MODEL,
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ],
    options={
        "temperature": 0.2,
        "num_predict": 400
    }
)

print("\n===== JENKINS RCA =====\n")
print(response["message"]["content"])
