import datetime
from kubernetes import client, config
from mcp import Server, tool

config.load_kube_config()
apps = client.AppsV1Api()

server = Server("sre-deployments")

@tool
def get_deployment_status(name: str, namespace: str = "default"):
    """Check rollout and health."""
    dep = apps.read_namespaced_deployment(name, namespace)
    return {
        "readyReplicas": dep.status.ready_replicas,
        "replicas": dep.spec.replicas,
        "updatedAt": dep.metadata.creation_timestamp.isoformat()
    }

if __name__ == "__main__":
    server.run_stdio()