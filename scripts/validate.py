#!/usr/bin/env python3
"""Validate compose templates WITHOUT Docker.
Checks: YAML parses, services exist, restart policy, healthchecks,
no :latest tags, logging rotation, .env.example CHANGE_ME, no obvious secrets.
This is NOT `docker compose config` — Docker is not required/installed here.
"""
import pathlib, re, sys
try:
    import yaml
except ImportError:
    print("FAIL: PyYAML not installed (pip install pyyaml)"); sys.exit(2)
ROOT = pathlib.Path(__file__).resolve().parent.parent
STACKS = ["lavalink-music-bot", "wordpress-stack", "node-api-stack"]
failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond: failures.append(msg)
for stack in STACKS:
    d = ROOT / stack
    print(f"\n== {stack} ==")
    compose = d / "compose.yaml"
    check(compose.exists(), f"{stack}/compose.yaml exists")
    check((d / ".env.example").exists(), f"{stack}/.env.example exists")
    check((d / "README.md").exists(), f"{stack}/README.md exists")
    if not compose.exists(): continue
    raw = compose.read_text()
    try:
        doc = yaml.safe_load(raw)
        check(isinstance(doc, dict), f"{stack}: YAML parses (safe_load)")
    except Exception as e:
        check(False, f"{stack}: YAML parses ({e})"); continue
    services = (doc or {}).get("services") or {}
    check(len(services) >= 2, f"{stack}: >=2 services ({list(services)})")
    check("volumes" in doc, f"{stack}: top-level volumes declared")
    check("networks" in doc, f"{stack}: top-level networks declared")
    for name, svc in services.items():
        svc = svc or {}
        check(svc.get("restart") == "unless-stopped", f"{stack}/{name}: restart unless-stopped")
        check("healthcheck" in svc, f"{stack}/{name}: healthcheck present")
        logging = svc.get("logging") or {}
        opts = logging.get("options") or {}
        check(opts.get("max-size") and opts.get("max-file"), f"{stack}/{name}: log rotation")
        img = str(svc.get("image", ""))
        if img and not img.endswith(":local"):
            check(":" in img and not img.endswith(":latest"), f"{stack}/{name}: pinned image {img}")
    env = (d / ".env.example").read_text() if (d/".env.example").exists() else ""
    check("CHANGE_ME" in env, f"{stack}: .env.example has CHANGE_ME placeholders")
    # crude secret scan: long hex/base64 assigned to PASSWORD/SECRET/TOKEN without CHANGE_ME
    for line in (raw + "\n" + env).splitlines():
        if re.search(r"(PASSWORD|SECRET|TOKEN)\s*[:=]\s*[\"\']?[A-Za-z0-9_\-]{24,}", line) and "CHANGE_ME" not in line and "${" not in line:
            check(False, f"{stack}: possible real secret: {line.strip()[:60]}")
    check(True, f"{stack}: secret scan done")
# stack-specific
wp = yaml.safe_load((ROOT/"wordpress-stack/compose.yaml").read_text())
check({"wordpress","db","redis"} <= set(wp["services"]), "wordpress: wordpress+db+redis")
api = yaml.safe_load((ROOT/"node-api-stack/compose.yaml").read_text())
deps = api["services"]["api"].get("depends_on") or {}
check(all((v or {}).get("condition")=="service_healthy" for v in deps.values()) and len(deps)==2,
      "node-api: depends_on service_healthy x2")
lav = yaml.safe_load((ROOT/"lavalink-music-bot/compose.yaml").read_text())
check(lav["services"]["lavalink"]["image"].endswith(":4"), "lavalink: pinned major :4")
check((ROOT/"lavalink-music-bot/application.yml").exists(), "lavalink: application.yml exists")
try:
    yaml.safe_load((ROOT/"lavalink-music-bot/application.yml").read_text())
    check(True, "lavalink: application.yml parses")
except Exception as e:
    check(False, f"lavalink: application.yml parses ({e})")
print(f"\nRESULT: {'ALL PASS' if not failures else str(len(failures))+' FAILURES'}")
sys.exit(1 if failures else 0)
