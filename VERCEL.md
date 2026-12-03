# Vercel Deployment

## Services

| Service | Root  | Framework | Public paths           |
|---------|-------|-----------|------------------------|
| `api`   | `api` | FastAPI   | `/api/*`, `/media/*`   |
| `web`   | `web` | Vite      | `/*` (SPA catch-all)   |

## Bindings

`web` → `api` via `VITE_API_URL` (injected by Vercel at build time).
The frontend's `api.ts` already reads `import.meta.env.VITE_API_URL` with a
fallback of `/api`, so relative-path calls work in both dev and production.

## Environment variables to set in Vercel dashboard

### api service
| Variable            | Value                              |
|---------------------|------------------------------------|
| `SECRET_KEY`        | 32-byte hex secret                 |
| `CSRF_SECRET`       | 32-byte hex secret                 |
| `KICK_CLIENT_ID`    | From dev.kick.com                  |
| `KICK_CLIENT_SECRET`| From dev.kick.com                  |
| `ALLOWED_ORIGINS`   | https://cnative-concept.vercel.app |
| `DEBUG`             | false                              |

### web service
No manual variables needed — `VITE_API_URL` is injected via the binding.

## SQLite warning

SQLite writes to the local filesystem which is ephemeral on Vercel.
The database will reset on every cold start and deploy.

This is acceptable for the concept demo.

Before production, migrate to [Turso](https://turso.tech) (hosted libSQL,
SQLite-compatible) and update `DATABASE_URL` to the Turso connection string.

## Deploy

```bash
# Install Vercel CLI if needed
npm i -g vercel

# From project root
vercel deploy
```
