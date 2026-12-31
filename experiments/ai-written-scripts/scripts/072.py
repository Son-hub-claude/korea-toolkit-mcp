# packages: kubernetes pyyaml
# task: generate Kubernetes deployment manifests
import yaml
from kubernetes import client

container = client.V1Container(
    name="web",
    image="nginx:1.27",
    ports=[client.V1ContainerPort(container_port=80)],
    env=[client.V1EnvVar(name="MODE", value="prod")],
    resources=client.V1ResourceRequirements(requests={"cpu": "100m", "memory": "128Mi"},
                                            limits={"memory": "256Mi"}),
    readiness_probe=client.V1Probe(http_get=client.V1HTTPGetAction(path="/", port=80),
                                   initial_delay_seconds=5, period_seconds=10),
)
labels = {"app": "web"}
deployment = client.V1Deployment(
    api_version="apps/v1",
    kind="Deployment",
    metadata=client.V1ObjectMeta(name="web", labels=labels),
    spec=client.V1DeploymentSpec(
        replicas=3,
        selector=client.V1LabelSelector(match_labels=labels),
        template=client.V1PodTemplateSpec(
            metadata=client.V1ObjectMeta(labels=labels),
            spec=client.V1PodSpec(containers=[container]),
        ),
    ),
)
service = client.V1Service(
    api_version="v1",
    kind="Service",
    metadata=client.V1ObjectMeta(name="web"),
    spec=client.V1ServiceSpec(selector=labels, ports=[client.V1ServicePort(port=80, target_port=80)]),
)

api = client.ApiClient()
manifests = [api.sanitize_for_serialization(obj) for obj in (deployment, service)]
with open("k8s.yaml", "w") as fh:
    yaml.safe_dump_all(manifests, fh, sort_keys=False)
print(open("k8s.yaml").read())
