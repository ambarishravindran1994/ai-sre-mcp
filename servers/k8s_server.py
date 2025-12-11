import json
from kubernetes import client, config
from mcp import Server, tool

config.load_kube_config()
v1 = client.CoreV1Api()
apps = client.AppsV1Api()

server = Server("sre-k8s")

@tool
def list_pods(namespace: str = "default"):
    """List all pods in a namespace."""
    pods = v1.list_namespaced_pod(namespace)
    return {"pods": [p.metadata.name for p in pods.items]}

@tool
def describe_pod(pod_name: str, namespace: str = "default"):
    """Describe a pod."""
    pod = v1.read_namespaced_pod(pod_name, namespace)
    return {"pod": pod.to_dict()}

@tool
def get_logs(pod_name: str, namespace: str = "default"):
    """Fetch logs for a pod."""
    logs = v1.read_namespaced_pod_log(pod_name, namespace)
    return {"pod": pod_name, "logs": logs}

@tool
def restart_deployment(name: str, namespace: str = "default"):
    """Trigger rolling restart."""
    deploy = apps.read_namespaced_deployment(name, namespace)
    deploy.spec.template.metadata.annotations = {
        "kubectl.kubernetes.io/restartedAt": datetime.datetime.utcnow().isoformat()
    }
    apps.patch_namespaced_deployment(name, namespace, deploy)
    return {"status": "restarted", "deployment": name}

if __name__ == "__main__":
    server.run_stdio()