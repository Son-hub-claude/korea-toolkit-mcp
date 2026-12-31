# packages: docker
# task: prepare Docker container configuration objects
import docker
from docker.types import EndpointConfig, Healthcheck, LogConfig, Mount, Resources, RestartPolicy, Ulimit

client = docker.DockerClient(base_url="tcp://127.0.0.1:2375", version="1.45")
low = docker.APIClient(base_url="tcp://127.0.0.1:2375", version="1.45")

mount = Mount(target="/data", source="appdata", type="volume", read_only=False)
health = Healthcheck(test=["CMD", "curl", "-f", "http://localhost/"], interval=30 * 10**9, retries=3)
log_config = LogConfig(type=LogConfig.types.JSON, config={"max-size": "10m"})

host_config = low.create_host_config(
    port_bindings={80: 8080},
    mounts=[mount],
    restart_policy={"Name": "on-failure", "MaximumRetryCount": 3},
    mem_limit="256m",
    log_config=log_config,
    ulimits=[Ulimit(name="nofile", soft=1024, hard=2048)],
)
networking = low.create_networking_config({"appnet": low.create_endpoint_config(aliases=["web"])})
config = low.create_container_config(
    image="nginx:alpine",
    command=None,
    environment={"MODE": "prod"},
    ports=[80],
    healthcheck=health,
    host_config=host_config,
    networking_config=networking,
    labels={"app": "demo"},
)

print(type(client).__name__, client.api.base_url)
for key, value in config.items():
    print(key, "=", value)
client.close()
low.close()
