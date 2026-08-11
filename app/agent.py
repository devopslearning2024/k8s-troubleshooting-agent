import os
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


def read_runbooks():
    content = ""

    for file in os.listdir("runbooks"):
        path = os.path.join("runbooks", file)

        if os.path.isfile(path):
            with open(path, "r") as f:
                content += f"\n\n===== {file} =====\n"
                content += f.read()

    return content


def list_namespaces():
    output = run_cmd("kubectl get ns --no-headers")
    return [line.split()[0] for line in output.splitlines() if line]


def list_pods(namespace):
    output = run_cmd(f"kubectl get pods -n {namespace} --no-headers")
    return [
        line.split()[0]
        for line in output.splitlines()
        if line and "No resources" not in line
    ]


def detect_issue_type(k8s_output):
    output = k8s_output.lower()

    checks = []

    if "crashloopbackoff" in output:
        checks.append("CrashLoopBackOff")

    if "imagepullbackoff" in output or "errimagepull" in output:
        checks.append("ImagePullBackOff / ErrImagePull")

    if "failedscheduling" in output or "0/" in output and "nodes are available" in output:
        checks.append("Pod Pending / Scheduling Issue")

    if "oomkilled" in output or "exit code: 137" in output:
        checks.append("OOMKilled / Memory Issue")

    if "liveness probe failed" in output:
        checks.append("Liveness Probe Failure")

    if "readiness probe failed" in output:
        checks.append("Readiness Probe Failure")

    if "node notready" in output or "notready" in output:
        checks.append("Node NotReady")

    if "endpoints: <none>" in output or "<none>" in output:
        checks.append("Service Endpoint Issue")

    if "unauthorized" in output or "pull access denied" in output or "no basic auth credentials" in output:
        checks.append("Registry Authentication Issue")

    if "connection refused" in output:
        checks.append("Application Port / Service Connection Issue")

    if "back-off restarting failed container" in output:
        checks.append("Container Restart Backoff")

    if not checks:
        checks.append("Unknown / Needs Analysis")

    return ", ".join(checks)


def troubleshoot(namespace, pod):
    k8s_output = run_cmd(f"./scripts/collect_k8s_info.sh {namespace} {pod}")

    issue_type = detect_issue_type(k8s_output)
    runbooks = read_runbooks()

    if len(k8s_output) > 8000:
        k8s_output = k8s_output[-8000:]

    prompt = f"""
You are a Kubernetes troubleshooting assistant.

Likely issue detected:
{issue_type}

Rules:
- Use only the provided kubectl output and runbooks.
- Do not suggest delete, restart, scale, redeploy, apply, helm upgrade, or argocd sync.
- Give only read-only verification commands.
- Explain in simple DevOps language.
- Keep the answer practical.

Runbooks:
{runbooks}

Kubectl output:
{k8s_output}

Give answer in this format:

1. Issue summary
2. Evidence found
3. Most likely root cause
4. Suggested fix
5. Safe verification commands
6. Risk level: Low / Medium / High
"""

    print(f"\nDetected issue type: {issue_type}")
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
            "num_predict": 350,
            "temperature": 0.2
        }
    )

    return response["message"]["content"]


if __name__ == "__main__":
    namespaces = list_namespaces()

    print("\nAvailable Namespaces:")
    for i, ns in enumerate(namespaces, start=1):
        print(f"{i}. {ns}")

    ns_choice = int(input("\nSelect namespace number: "))
    namespace = namespaces[ns_choice - 1]

    pods = list_pods(namespace)

    if not pods:
        print(f"No pods found in namespace: {namespace}")
        exit(1)

    print("\nAvailable Pods:")
    for i, pod in enumerate(pods, start=1):
        print(f"{i}. {pod}")

    pod_choice = int(input("\nSelect pod number: "))
    pod = pods[pod_choice - 1]

    print(f"\nSelected namespace: {namespace}")
    print(f"Selected pod: {pod}")

    answer = troubleshoot(namespace, pod)

    print("\n===== ANALYSIS =====\n")
    print(answer)
