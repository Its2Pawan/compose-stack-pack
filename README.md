# Compose Stack Pack

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Docker Compose](https://img.shields.io/badge/Docker%20Compose-v2-2496ED?logo=docker&logoColor=white)](https://docs.docker.com/compose/)
[![Templates](https://img.shields.io/badge/stacks-3-success.svg)](#stacks)

Production-ready **Docker Compose templates** by [Its2Pawan](https://github.com/Its2Pawan) — pinned image versions, healthchecks, log rotation, resource limits, internal networks, and `CHANGE_ME` secret placeholders. No `latest` tags, no real secrets, no database ports exposed to the internet.

**Keywords:** docker-compose, docker, lavalink, discord-music-bot, wordpress, mariadb, redis, nodejs, postgres, self-hosting, homelab, production-template

## Stacks
| Stack | Services | Images (pinned) | Exposed |
|---|---|---|---|
| [lavalink-music-bot](lavalink-music-bot/) | Lavalink + Node bot | `ghcr.io/lavalink-devs/lavalink:4`, your bot build | nothing (internal only) |
| [wordpress-stack](wordpress-stack/) | WordPress + MariaDB + Redis | `wordpress:6-php8.3-apache`, `mariadb:11.4`, `redis:7.4-alpine` | `127.0.0.1:8080` |
| [node-api-stack](node-api-stack/) | Node API + Postgres + Redis | your API build, `postgres:16-alpine`, `redis:7.4-alpine` | `127.0.0.1:3000` |

## Direct use

Clone once, then run the stack you want. Every stack needs its `.env`
filled in first (replace every `CHANGE_ME` — the stacks refuse to start
with a required secret missing).

```bash
git clone https://github.com/Its2Pawan/compose-stack-pack.git
cd compose-stack-pack
```

### WordPress stack (WordPress + MariaDB + Redis)

```bash
cd wordpress-stack
cp .env.example .env        # replace every CHANGE_ME value
docker compose config       # review the rendered config on YOUR machine
docker compose up -d
docker compose ps           # wait for (healthy)
# site: http://127.0.0.1:8080 (localhost only — put a TLS reverse proxy in front)
docker compose logs -f wordpress
```

### Node API stack (Node API + Postgres + Redis)

```bash
cd node-api-stack
cp .env.example .env        # replace every CHANGE_ME value
# put your API code in ./api/ with a Dockerfile (see api/Dockerfile.example),
# exposing GET /health
docker compose config
docker compose up -d --build
docker compose ps           # wait for (healthy)
curl http://127.0.0.1:3000/health
```

### Lavalink music bot stack (Lavalink + Node bot)

```bash
cd lavalink-music-bot
cp .env.example .env        # DISCORD_TOKEN + LAVALINK_PASSWORD, no CHANGE_ME left
# put your bot code in ./bot/ with a Dockerfile (see bot/Dockerfile.example)
docker compose config
docker compose up -d --build
docker compose ps           # bot starts only after Lavalink is (healthy)
docker compose logs -f lavalink bot
# Lavalink itself is internal-only: nothing is published to the host.
```

Stop any stack with `docker compose down` (add `-v` only if you also
want to delete its data volumes).

> Note: this pack publishes no images of its own — there is no
> `docker pull ghcr.io/its2pawan/compose-stack-pack`. The stacks pull
> their pinned upstream images (WordPress, MariaDB, Postgres, Redis,
> Lavalink) and build your bot/API locally. Prebuilt template images
> live in the sister repo:
> [dockerfile-templates](https://github.com/Its2Pawan/dockerfile-templates)
> (`ghcr.io/its2pawan/python-api`, `node-api`, `java-lavalink`,
> `static-site` — pullable after that repo's build workflow has run and
> its packages are set to Public).

## Validation (honest note)
These templates were validated on the build machine with `scripts/validate.py` (PyYAML `safe_load` + structure checks: restart policy, healthchecks, pinned tags, log rotation, placeholders, secret scan). **Docker was not installed on that machine, so `docker compose config` was NOT run there** — run it yourself after copying `.env` (see Direct use). Do not treat YAML-parse validation as a full Compose render.

CI closes that gap: the [validate workflow](.github/workflows/validate.yml)
runs on every push/PR — `scripts/validate.py` plus a real
`docker compose config` render for each of the three stacks on a
GitHub-hosted runner (which ships Docker). It only counts as verified
once that workflow has actually run green on GitHub.

```bash
python3 scripts/validate.py   # needs PyYAML: pip install pyyaml
```

## Security defaults
- Databases/caches/Lavalink: no host ports, `internal: true` network.
- App ports bound to `127.0.0.1` — front them with a TLS reverse proxy (Caddy/Nginx/Traefik).
- Non-root users where the image supports it, `no-new-privileges`, `cap_drop: ALL` where safe, read-only rootfs for Node services.
- `.env` is never committed; only `.env.example` with `CHANGE_ME` placeholders ships.

## FAQ
**1. Why no `latest` tags?** `latest` breaks production silently on a random pull. Pinned majors (`:4`, `:16-alpine`) update deliberately.
**2. Can I expose WordPress/API directly?** Technically yes, but don't — keep the localhost bind and add a reverse proxy with HTTPS.
**3. Where do secrets go?** Only in your local `.env`. Every stack fails fast (`:?`) if a required secret is missing.
**4. How do I update a stack?** Bump the pinned tag, `docker compose pull && docker compose up -d`, check health, keep volume backups first.

## Author & links
- GitHub: [Its2Pawan](https://github.com/Its2Pawan) · HQ: https://its2pawan.github.io/its2pawan-hq/ · Portfolio: https://its2pawan.us.ci
- Sponsor/support: see the GitHub profile above.

## License
[MIT](LICENSE) © Its2Pawan
