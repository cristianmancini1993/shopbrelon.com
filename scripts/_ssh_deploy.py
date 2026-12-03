"""Deploy shopbrelon.com to Hostinger VPS via SSH."""
import os
import sys

import paramiko

HOST = os.environ.get("DEPLOY_HOST", "179.198.206.110")
USER = os.environ.get("DEPLOY_USER", "root")
REPO = os.environ.get("DEPLOY_REPO_PATH", "/var/www/shopbrelon.com")

password = os.environ.get("SSH_PASS")
if not password:
    raise SystemExit("SSH_PASS is missing")

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(
    HOST,
    username=USER,
    password=password,
    timeout=30,
    allow_agent=False,
    look_for_keys=False,
)

cmd = (
    f"cd {REPO} && DEPLOY_REPO_PATH={REPO} bash scripts/server-deploy.sh "
    f"&& git log -1 --oneline "
    f"&& grep -o 'The Media Scalers LTD' index.html | head -1"
)
stdin, stdout, stderr = client.exec_command(cmd, timeout=300)
out = stdout.read().decode("utf-8", "replace")
err = stderr.read().decode("utf-8", "replace")
code = stdout.channel.recv_exit_status()
client.close()

if out.strip():
    print(out.strip())
if err.strip():
    print(err.strip(), file=sys.stderr)
if code != 0:
    raise SystemExit(f"deploy failed (exit {code})")
if "The Media Scalers LTD" not in out:
    raise SystemExit("deploy ran but company name not found in index.html")
print("DEPLOY_OK")
