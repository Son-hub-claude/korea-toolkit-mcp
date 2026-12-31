# packages: paramiko
# task: generate SSH keys and parse SSH config
import io

import paramiko

key = paramiko.RSAKey.generate(2048)
key.write_private_key_file("id_rsa_demo", password="pass123")
public_line = f"{key.get_name()} {key.get_base64()} demo@host"
with open("id_rsa_demo.pub", "w") as fh:
    fh.write(public_line + "\n")
print(public_line[:60], "...")

loaded = paramiko.RSAKey.from_private_key_file("id_rsa_demo", password="pass123")
print("fingerprint:", loaded.get_fingerprint().hex(":"), loaded.get_bits())

buf = io.StringIO()
loaded.write_private_key(buf)
buf.seek(0)
again = paramiko.RSAKey.from_private_key(buf)
print("round trip ok:", again == key)

signature = key.sign_ssh_data(b"challenge", "rsa-sha2-256")
signature.rewind()
print("verified:", key.verify_ssh_sig(b"challenge", signature))

ssh_config = paramiko.SSHConfig.from_text("""
Host web
    HostName 10.0.0.5
    User deploy
    Port 2222
""")
print(ssh_config.lookup("web"))

hosts = paramiko.HostKeys()
hosts.add("10.0.0.5", key.get_name(), key)
hosts.save("known_hosts_demo")

client = paramiko.SSHClient()
client.load_host_keys("known_hosts_demo")
client.set_missing_host_key_policy(paramiko.RejectPolicy())
print(list(client.get_host_keys().keys()))
client.close()
