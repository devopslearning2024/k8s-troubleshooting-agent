import subprocess
from ollama import chat

MODEL = "llama3.2:3b"


def run_cmd(cmd):
    print(f"\nRunning: {cmd}")
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            timeout=30
        )
        return result.stdout + "\n" + result.stderr
    except subprocess.TimeoutExpired:
        return "Command timed out"


def list_namespaces():
    output = run_cmd("kubectl get ns --no-headers")
    return [line.split()[0] for line in output.splitlines() if line]


def analyze_namespace(namespace):
    pod_status = run_cmd(f"kubectl get pods -n {namespace} -o wide")
    events = run_cmd(f"kubectl get events -n {namespace} --sort-by=.lastTimestamp | tail -40")
    resources = run_cmd(f"kubectl top pods -n {namespace} 2>/dev/null")
    services = run_cmd(f"kubectl get svc -n {namespace}")
    endpoints = run_cmd(f"kubectl get endpoints -n {namespace}")

    combined_output = f"""
===== POD STATUS =====
{pod_status}

===== EVENTS =====
{events}

===== RESOURCE USAGE =====
{resources}

===== SERVICES =====
{services}

===== ENDPOINTS =====
{endpoints}
"""

    if len(combined_output) > 9000:
        combined_output = combined_output[-9000:]

    prompt = f"""
You are an SRE Kubernetes namespace health checker.

Analyze the namespace health using only the kubectl output below.

Rules:
- Do not suggest delete, restart, scale, apply, redeploy, helm upgrade, or argocd sync.
- Only suggest read-only kubectl verification commands.
- Keep answer practical and short.

Kubectl output:
{combined_output}

Give answer in this format:

1. Namespace health summary
2. Unhealthy pods
3. Restarts / CrashLoopBackOff / Pending issues
4. Service or endpoint issues
5. Resource usage concerns
6. Recent important events
7. Safe verification commands
8. Risk level: Low / Medium / High
"""

    print("\nCalling Ollama...")

    response = chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        options={
            "num_predict": 400,
            "temperature": 0.2
        }
    )

    return response["message"]["content"]


if __name__ == "__main__":
    namespaces = list_namespaces()

    print("\nAvailable Namespaces:")
    for i, ns in enumerate(namespaces, start=1):
        print(f"{i}. {ns}")

    choice = int(input("\nSelect namespace number: "))
    namespace = namespaces[choice - 1]

    print(f"\nSelected namespace: {namespace}")

    answer = analyze_namespace(namespace)

    print("\n===== NAMESPACE HEALTH REPORT =====\n")
    print(answer)
