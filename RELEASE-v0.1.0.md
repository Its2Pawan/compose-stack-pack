# Compose Stack Pack v0.1.0 — Release Notes

First public release of **Compose Stack Pack**: production-ready Docker Compose templates with pinned image versions, healthchecks, log rotation, resource limits, internal networks, and `CHANGE_ME` secret placeholders. No `latest` tags, no real secrets, no database ports exposed to the internet.

## Features

- Three stacks:
  - `lavalink-music-bot` — Lavalink (`ghcr.io/lavalink-devs/lavalink:4`) + your Node bot build; nothing exposed (internal only).
  - `wordpress-stack` — WordPress (`wordpress:6-php8.3-apache`) + MariaDB (`mariadb:11.4`) + Redis (`redis:7.4-alpine`); app on `127.0.0.1:8080`.
  - `node-api-stack` — your Node API build + Postgres (`postgres:16-alpine`) + Redis (`redis:7.4-alpine`); app on `127.0.0.1:3000`.
- Security defaults: databases/caches/Lavalink have no host ports and sit on an `internal: true` network; app ports bind to `127.0.0.1` for a TLS reverse proxy (Caddy/Nginx/Traefik); non-root where supported, `no-new-privileges`, `cap_drop: ALL` where safe, read-only rootfs for Node services.
- Secrets only in your local `.env` (never committed); only `.env.example` with `CHANGE_ME` placeholders ships, and stacks fail fast (`:?`) if a required secret is missing.
- Structure validator: `scripts/validate.py` checks restart policy, healthchecks, pinned tags, log rotation, placeholders, and scans for secrets.

## Install

There is no npm/PyPI registry package for this template pack — it is installed by cloning the Git repository (that is the registry-free, intended route):

```bash
git clone https://github.com/Its2Pawan/compose-stack-pack.git
cd compose-stack-pack
git checkout v0.1.0   # pin this release, once the tag exists

cd wordpress-stack          # or lavalink-music-bot / node-api-stack
cp .env.example .env        # replace every CHANGE_ME value
docker compose config       # review the rendered config on YOUR machine
docker compose up -d
docker compose ps           # wait for (healthy)
docker compose logs -f
```

Optional template validation (needs PyYAML):

```bash
pip install pyyaml
python3 scripts/validate.py
```

## Honest limits

- Templates were validated with `scripts/validate.py` (PyYAML `safe_load` + structure checks) on a machine **without Docker installed**, so `docker compose config` was not run there. YAML-parse validation is not a full Compose render — run `docker compose config` yourself before first use.
- These are starting templates, not a managed platform: you still own TLS/reverse proxy, backups, updates (bump pinned tags deliberately), and monitoring.
- App ports are localhost-bound by design; exposing WordPress/API directly to the internet is possible but not recommended.
- This is a first `0.1.0` release; stack layout and defaults may still change before `1.0.0`.

## Author

Built by **Pawan Kumar (Its2Pawan)**.

- GitHub: https://github.com/Its2Pawan
- HQ: https://its2pawan.github.io/its2pawan-hq/
- Portfolio: https://its2pawan.us.ci
- Sponsor: https://github.com/sponsors/ALLAY-XD-20

## License

MIT — see `LICENSE` in the repository.
