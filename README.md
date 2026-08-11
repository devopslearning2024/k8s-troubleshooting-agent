# Kubernetes Troubleshooting Agent

Version 1

Features:

- Select namespace
- Select pod
- Collect pod logs
- Analyze logs using Ollama
- Suggest root cause
- Suggest safe verification commands

Requirements:

- Ubuntu
- Python 3
- kubectl configured
- Ollama installed
- llama3.2:3b model

Install:

```bash
pip3 install -r requirements.txt
ollama pull llama3.2:3b
```

Run:

```bash
python3 app/agent.py
```
