# packages: pyyaml
# task: read, modify and write a YAML config
from pathlib import Path

import yaml

sample = """
defaults: &defaults
  retries: 3
  timeout: 10
services:
  api:
    <<: *defaults
    port: 8000
  worker:
    <<: *defaults
    concurrency: 4
"""

path = Path("config.yaml")
path.write_text(sample)

with path.open() as fh:
    config = yaml.safe_load(fh)

config["services"]["api"]["port"] = 9000
config["services"]["scheduler"] = {"interval": "5m", "enabled": True}

with path.open("w") as fh:
    yaml.safe_dump(config, fh, sort_keys=False, default_flow_style=False)

for name, svc in config["services"].items():
    print(name, svc)

docs = list(yaml.safe_load_all("a: 1\n---\nb: 2\n"))
print("documents:", docs)
print(path.read_text())
