# Node API Stack
Node API + PostgreSQL 16 + Redis 7.4. API starts only after DB and Redis are `service_healthy`.
## Quickstart
```bash
cp .env.example .env   # replace every CHANGE_ME
# put API code in ./api/ (see api/Dockerfile.example), expose GET /health
docker compose up -d --build
curl http://127.0.0.1:3000/health
```
## Migrations
Run migrations as a one-off before/after deploy, never baked into every replica boot blindly:
```bash
docker compose run --rm api npm run migrate
```
Make migrations idempotent and backwards-compatible for zero-downtime deploys.
## Security
- DB/Redis unpublished, internal network only; API bound to localhost — put a TLS reverse proxy in front for production.
- Non-root API, read-only rootfs, log rotation, resource limits.
