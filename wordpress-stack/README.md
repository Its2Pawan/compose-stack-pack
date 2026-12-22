# WordPress Stack
WordPress 6 (PHP 8.3) + MariaDB 11.4 + Redis 7.4 object cache.
## Quickstart
```bash
cp .env.example .env   # replace every CHANGE_ME
docker compose up -d
# site: http://127.0.0.1:8080 (localhost only by design)
```
## Reverse proxy (production)
Do **not** expose port 80/8080 directly to the internet. Put Caddy/Nginx/Traefik in front with TLS, proxying to `127.0.0.1:8080`, e.g. Caddy: `example.com { reverse_proxy 127.0.0.1:8080 }`. Set WordPress site URL to the https domain and keep `FORCE_SSL_ADMIN`.
## Redis object cache
Redis alone does nothing until you install the **Redis Object Cache** plugin in wp-admin and click Enable. `WP_REDIS_HOST` is already injected.
## Security / ops
- DB and Redis have no host ports; only WordPress is bound, to localhost.
- Back up `wordpress-data` + `db-data` together; test restores.
- Update pinned tags deliberately (6 -> 6.x), never float on `latest`.
