# Tech and conventions

- Frontend: React, TypeScript, Vite, React Router, CSS Modules with CSS variables.
- Backend: FastAPI, SQLAlchemy, Alembic, SQLite (WAL mode).
- Hosting: Ubuntu/Debian VPS, Caddy, Cloudflare DNS and proxy.
- Embers: 2D canvas. Add Three.js / React Three Fiber only if the owner asks after seeing the 2D version.
- Admin code is a separate lazy-loaded bundle.
- Secrets only in environment variables; commit `.env.example`, never `.env`.
- Tests: pytest (API), Vitest (units), Playwright (key flows).
- Do not add a dependency where a few lines of CSS or code will do.
