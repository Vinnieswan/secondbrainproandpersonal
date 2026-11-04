"""Test the local review image with disposable credentials and a disposable volume."""
import json
import os
import secrets
import subprocess
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

app = Path(__file__).resolve().parents[1]
suffix = secrets.token_hex(5)
container, volume = f"dhl-contact-review-{suffix}", f"dhl-contact-review-state-{suffix}"
image = os.environ.get("DHL_REVIEW_IMAGE", "dhl-contact-map:review")
password, session_key = secrets.token_urlsafe(32), secrets.token_urlsafe(48)
environment = os.environ.copy()
for key in ["DOCKER_HOST", "DOCKER_CONTEXT", "DOCKER_TLS", "DOCKER_TLS_VERIFY", "DOCKER_CERT_PATH"]:
    environment.pop(key, None)


def docker(*args):
    return subprocess.check_output(["docker", "--host=unix:///var/run/docker.sock", *args], env=environment, text=True, stderr=subprocess.STDOUT).strip()


with tempfile.TemporaryDirectory(prefix="dhl-container-review-") as directory:
    env_file = Path(directory) / "review.env"
    env_file.write_text("\n".join(["NODE_ENV=production", "AUTH_MODE=password", f"ACCESS_PASSWORD={password}",
                                  f"SESSION_SECRET={session_key}", "PUBLIC_ORIGIN=https://dhl-review.internal.example", "COOKIE_SECURE=true"]))
    env_file.chmod(0o600)
    try:
        docker("volume", "create", volume)
        docker("run", "--detach", "--name", container, "--env-file", str(env_file), "--read-only", "--cap-drop=ALL",
               "--security-opt", "no-new-privileges:true", "--tmpfs", "/tmp:size=16m", "--mount", f"type=volume,src={volume},dst=/var/lib/dhl-contact-map",
               "--publish", "127.0.0.1::3000", image)
        binding = docker("port", container, "3000/tcp").splitlines()[0]
        base = "http://" + binding

        def request(path, body=None, cookie=None):
            headers = {"Origin": "https://dhl-review.internal.example"}
            if cookie:
                headers["Cookie"] = cookie
            if body is not None:
                headers["Content-Type"] = "application/json"
            method = "PUT" if path.startswith("/api/activity/") else "POST" if body is not None else "GET"
            req = urllib.request.Request(base + path, headers=headers, data=json.dumps(body).encode() if body is not None else None, method=method)
            try:
                with urllib.request.urlopen(req, timeout=4) as response:
                    return response.status, dict(response.headers), response.read()
            except urllib.error.HTTPError as error:
                return error.code, dict(error.headers), error.read()

        def ready():
            for _ in range(80):
                try:
                    if request("/healthz")[0] == 200:
                        return
                except (OSError, urllib.error.URLError):
                    pass
                time.sleep(.2)
            raise RuntimeError("Review container did not become healthy")

        ready()
        assert request("/api/snapshot")[0] == 401
        status, headers, _ = request("/api/login", {"password": password})
        assert status == 200 and "Secure" in headers["Set-Cookie"] and "HttpOnly" in headers["Set-Cookie"]
        cookie = headers["Set-Cookie"].split(";")[0]
        snapshot = json.loads(request("/api/snapshot", cookie=cookie)[2])
        assert len(snapshot["contacts"]) == 123
        target = "dhl:tim-robertson"
        value = {"status": "follow_up", "pinned": True, "notes": "Disposable container smoke-test note.", "nextCall": "2026-11-06", "version": 0}
        assert request("/api/activity/" + target, value, cookie)[0] == 200
        docker("restart", container)
        # Docker may choose a new host port for an ephemeral published binding.
        base = "http://" + docker("port", container, "3000/tcp").splitlines()[0]
        ready()
        saved = json.loads(request("/api/activity", cookie=cookie)[2])[target]
        assert saved["notes"] == value["notes"] and saved["version"] == 1
        assert docker("inspect", container, "--format", "{{.Config.User}}") == "node"
        assert docker("inspect", container, "--format", "{{.HostConfig.ReadonlyRootfs}}") == "true"
        assert request("/data/dhl.json")[0] == 404
        result = {"container_build": "passed", "protected_contacts": "passed", "production_secure_cookie": "passed",
                  "read_only_non_root_runtime": "passed", "notes_survive_container_restart": "passed",
                  "all_123_present": True, "image_id": docker("image", "inspect", image, "--format", "{{.Id}}")}
        (app / "validation").mkdir(exist_ok=True)
        (app / "validation/container-smoke.json").write_text(json.dumps(result, indent=2) + "\n")
        print(json.dumps(result, indent=2))
    finally:
        try:
            docker("rm", "--force", container)
        finally:
            docker("volume", "rm", volume)
