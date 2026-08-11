import subprocess
from ollama import chat

model = "llama3.2:3b"

namespace = input("Enter namespace: ").strip()

pods = subprocess.run(
    f"kubectl get pods -n {namespace} --no-headers",
    shell=True,
    capture_output=True,
    text=True
).stdout

pod_list = [line.split()[0] for line in pods.strip().split("\n") if line]

print("\nAvailable Pods:")
for i, pod in enumerate(pod_list, start=1):
    print(f"{i}. {pod}")

choice = int(input("\nSelect pod number: "))
pod = pod_list[choice - 1]

print(f"\nSelected Pod: {pod}")

def run_cmd(cmd):
    print(f"Running: {cmd}")
    result = subprocess.run(
        cmd,
        shell=True,
        capture_output=True,
        text=True,
        timeout=20
    )
    return result.stdout + result.stderr

logs = run_cmd(f"kubectl logs {pod} -n {namespace} --tail=20")

if len(logs) > 3000:
    logs = logs[-3000:]

print("\nLogs collected. Characters:", len(logs))
print(logs[:1000])

print("\nCalling Ollama...")

response = chat(
    model=model,
    messages=[
        {
            "role": "user",
            "content": f"""
Analyze this Kubernetes log briefly.

Logs:
{logs}

Give:
1. Root cause
2. Evidence
3. Suggested fix
4. Read-only verification command
"""
        }
    ],
    options={
        "num_predict": 150,
        "temperature": 0.2
    }
)

print("\nResponse received:")
print(response["message"]["content"])
