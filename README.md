# AI-Augmented SRE Assistant
🚀 AI-Augmented SRE Assistant (MCP Server Suite)
Modern SRE tooling powered by the Model Context Protocol (MCP)
Kubernetes Debugging • Log Analysis • Deployment Insights • AI On-Call Automation

📌 Overview

This project implements a set of production-grade MCP (Model Context Protocol) servers that enable an LLM (ChatGPT, Claude, etc.) to interact directly with real SRE/DevOps systems in a safe, permissioned, deterministic way.

The AI can:

Investigate failing Kubernetes pods

Analyze logs from services

Inspect deployment health

Suggest RCA (Root Cause Analysis)

Generate remediation steps

Automate safe SRE workflows

This repository is designed to be both a learning reference and a portfolio project demonstrating the future of AI-augmented DevOps & SRE.

🧠 What This Project Demonstrates
```
✔ How MCP works in real-world SRE tasks
✔ How LLMs can safely inspect infra without full access
✔ How to expose tools and resources to an AI
✔ How AI can help debug, analyze, and automate SRE workflows
✔ A complete working example of AI + Infra convergence (2026 skillset)
```


📁 Repository Structure
```
ai-sre-mcp/
│
├── servers/
│   ├── k8s_server.py        # Kubernetes debugging tools
│   ├── log_server.py        # Log inspection tools
│   └── deployment_server.py # Deployment health insights
│
├── examples/
│   ├── diagnose_pod.txt
│   ├── analyze_logs.txt
│   └── summarize_incident.txt
│
├── README.md
└── requirements.txt
```

⚙️ Capabilities
```
🔹 1. Kubernetes Debugging Server

Tools exposed:

List pods

Describe pods

Retrieve logs

Restart deployments

Inspect restarts & statuses

Use cases:

CrashLoopBackOff analysis

Pod misconfiguration debugging

Deployment rollout checks

Node-level investigation (future expansion)

🔹 2. Log Analysis Server

Tools exposed:

List available log files

Read specific logs

Use cases:

Error spike analysis

Latency pattern detection

AI-driven anomaly detection

Incident summaries & RCA generation

🔹 3. Deployment Health Server

Tools exposed:

Get deployment replica status

Inspect readiness & health

Analyze rollout timestamps

Use cases:

Post-deployment verification

Canary analysis

Rollout stability checks

```

📦 Installation & Setup
1. Clone the repository
git clone https://github.com/ambarishravindran1994/ai-sre-mcp.git
cd ai-sre-mcp

2. Install dependencies
pip install -r requirements.txt

3. Ensure you have:

Python 3.10+

Access to a Kubernetes cluster (kubectl configured)

Some sample logs in ./demo-logs/ (or configure your own directory)

🏃‍♂️ Running the MCP Servers

Each server uses stdio transport, the default for local MCP.

Run Kubernetes server:
python servers/k8s_server.py

Run log server:
python servers/log_server.py

Run deployment server:
python servers/deployment_server.py


Configure them as MCP tools in ChatGPT or any MCP-compatible LLM client.

🧪 Example Workflows (Copy/Paste Into the AI Chat)

These examples are located in the examples/ folder.

1. Diagnose a CrashLoopBackOff pod
Use the tools from the k8s_server:

1. list_pods(namespace="payments")
2. describe_pod(pod_name="payments-api-123", namespace="payments")
3. get_logs(pod_name="payments-api-123")

Identify why the pod is restarting and suggest mitigation steps.

2. Analyze logs for high latency
Use the log_server tools:

1. list_logs()
2. get_log("payments-api.log")

Find any anomalies, spikes, or patterns causing high latency.
Provide a summary and possible root causes.

3. Verify deployment after a release
Use tools from deployment_server:

1. get_deployment_status("checkout-service", namespace="prod")

Explain if the deployment is healthy and if all replicas are updated.

🧩 Architecture Diagram
```
              +------------------+
              |   LLM Client     |
              | (ChatGPT/Claude) |
              +--------+---------+
                       |
                 MCP Protocol
                       |
        ---------------------------------
        |               |               |
+---------------+ +----------------+ +-------------------+
| K8s MCP Server| | Log MCP Server | | Deployment Server |
+-------+-------+ +-------+--------+ +---------+---------+
        |                 |                    |
 Kubernetes API     App Log Files        K8s Deployment API
 ```
