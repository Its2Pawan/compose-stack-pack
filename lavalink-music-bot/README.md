# Lavalink Music Bot Stack
Lavalink v4 + a Node.js Discord music bot on a private internal network. Lavalink is **not** exposed to the internet by default.
## Quickstart
```bash
cp .env.example .env   # replace every CHANGE_ME
# put your bot code in ./bot/ with a Dockerfile (see bot/Dockerfile.example)
docker compose up -d --build
docker compose logs -f lavalink bot
```
## Notes
- `application.yml` ships with a placeholder password; the real one comes from `.env` via `LAVALINK_SERVER_PASSWORD`. Keep them in sync or remove the yaml password line if your Lavalink build prefers env-only.
- Bot waits for `service_healthy` before starting.
- Resource limits, log rotation (10m x 3), `no-new-privileges`, `cap_drop: ALL`, read-only bot rootfs.
## Security
- Never commit `.env` or a real `application.yml` password.
- Keep port 2333 unpublished; if you must debug, bind `127.0.0.1` only.
- Rotate `LAVALINK_PASSWORD` and `DISCORD_TOKEN` if leaked.
