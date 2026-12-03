# ClassicNative

Personal website for ClassicNative - streamer and content creator.

## Features

- Live Kick.com stream status and player embeds
- Curated wins and accomplishments showcase
- VOD and clip library
- Private admin panel with TOTP authentication
- First-party analytics
- Responsive design with ember atmosphere

## Tech Stack

- **Frontend**: React, TypeScript, Vite, React Router, CSS Modules
- **Backend**: FastAPI, SQLAlchemy, Alembic, SQLite
- **Streaming**: Kick.com API and player embeds
- **Deployment**: Ubuntu/Debian VPS with Caddy and Cloudflare

## Quick Start

### Prerequisites

- Python 3.11+ (3.11 or 3.12 recommended for best compatibility)
- Node.js 20+
- Git

### Setup

1. Clone and enter the project:
```bash
cd classicnative
```

2. Copy environment template and configure:
```bash
cp .env.example .env
# Edit .env with your Kick credentials and secrets
```

3. Install dependencies and start dev servers:
```bash
npm run dev
```

**Note**: If you encounter Python dependency issues (especially with Pillow on Python 3.15), see `TROUBLESHOOTING.md`.

This single command will:
- Install Python dependencies (if needed)
- Install Node dependencies (if needed)
- Run database migrations
- Start the FastAPI backend (port 8000)
- Start the Vite dev server (port 5173)

### Create Admin Account

```bash
python -m api.create_admin
```

Follow the prompts to set username, password, and TOTP secret.

## Project Structure

```
├── web/              # React frontend
│   ├── src/
│   │   ├── pages/    # Public and admin pages
│   │   ├── components/
│   │   ├── styles/
│   │   └── lib/      # Utilities and API client
│   └── public/
├── api/              # FastAPI backend
│   ├── app/
│   │   ├── routers/  # API endpoints
│   │   ├── models/   # SQLAlchemy models
│   │   ├── services/ # Business logic
│   │   └── core/     # Config and security
│   ├── migrations/   # Alembic migrations
│   └── tests/
├── deploy/           # Deployment configs
└── assets/           # Brand assets and references

```

## Development

- Frontend dev server: http://localhost:5173
- Backend API: http://localhost:8000
- API docs: http://localhost:8000/docs

## Testing

```bash
# Backend tests
npm run test:api

# Frontend tests
npm run test:web

# E2E tests
npm run test:e2e
```

## Deployment

See `deploy/README.md` for production deployment instructions.

## License

Private - All Rights Reserved
