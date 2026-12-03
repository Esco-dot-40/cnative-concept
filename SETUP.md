# ClassicNative Setup Guide

## Prerequisites

Before running this project, ensure you have:

1. **Python 3.11 or 3.12** installed (recommended)
   - Download from https://www.python.org/downloads/
   - **Note**: Python 3.15 may have compatibility issues with some dependencies
   - Make sure `python` or `py` command works in terminal

2. **Node.js 20 or higher** installed
   - Download from https://nodejs.org/
   - Make sure `node` and `npm` commands work in terminal

3. **Git** (optional, for version control)

### Python Version Note

If you have Python 3.15 and encounter Pillow installation errors, either:
- Use Python 3.11 or 3.12 instead (recommended)
- See `TROUBLESHOOTING.md` for alternative solutions

## Initial Setup

### 1. Configure Environment Variables

The `.env` file has been created with development defaults. Update these values:

```env
# Get your Kick API credentials from https://dev.kick.com/
KICK_CLIENT_ID=your_actual_client_id
KICK_CLIENT_SECRET=your_actual_secret

# Generate secure secrets for production:
# openssl rand -hex 32
SECRET_KEY=your_secure_secret_key
CSRF_SECRET=your_secure_csrf_secret
```

### 2. Install Dependencies

#### Option A: Automatic (Recommended)
```bash
npm run dev
```

This single command will:
- Install all Python dependencies
- Install all Node.js dependencies
- Start both the API and web dev servers

#### Option B: Manual

**Install Python dependencies:**
```bash
cd api
pip install -r requirements.txt
cd ..
```

**Install Node.js dependencies:**
```bash
cd web
npm install
cd ..
```

### 3. Start Development Servers

```bash
npm run dev
```

This starts:
- **Frontend** at http://localhost:5173
- **Backend API** at http://localhost:8000
- **API Docs** at http://localhost:8000/api/docs

### 4. Create Admin Account (Later)

After Task 4 is implemented:
```bash
cd api
python -m create_admin
```

## Development Workflow

### Running Tests

```bash
# All tests
npm test

# Backend only
npm run test:api

# Frontend only  
npm run test:web

# E2E tests (after Playwright is configured)
npm run test:e2e
```

### Building for Production

```bash
npm run build
```

Output will be in `web/dist/`

## Project Structure

```
classicnative/
├── api/                    # FastAPI backend
│   ├── app/
│   │   ├── routers/        # API endpoints
│   │   ├── models/         # Database models (Task 3)
│   │   ├── services/       # Business logic
│   │   └── core/           # Config & security
│   ├── migrations/         # Alembic migrations (Task 3)
│   ├── tests/              # pytest tests
│   └── requirements.txt
├── web/                    # React frontend
│   ├── src/
│   │   ├── pages/          # Route pages
│   │   ├── admin/          # Admin panel (Task 4+)
│   │   ├── components/     # React components
│   │   ├── styles/         # CSS modules & tokens
│   │   └── lib/            # API client & utilities
│   └── package.json
├── assets/                 # Brand assets & references
│   ├── brand/              # Banner, mascot, wordmark
│   └── reference/          # Design references
├── media/                  # Uploaded media (created at runtime)
├── deploy/                 # Production deployment configs (Task 14)
├── .kiro/                  # Kiro IDE configuration
│   ├── specs/              # Feature specifications
│   └── steering/           # Project guidelines
├── .env                    # Environment variables (DO NOT COMMIT)
├── .env.example            # Template for .env
└── README.md
```

## Troubleshooting

### Python not found
- Make sure Python 3.11+ is installed
- Try `py` instead of `python` on Windows
- Check that Python is in your PATH

### Node not found
- Install Node.js from https://nodejs.org/
- Restart your terminal after installation

### Port already in use
- Frontend (5173): Another Vite server may be running
- Backend (8000): Another FastAPI/uvicorn instance may be running
- Kill the processes or change ports in config

### CORS errors
- Make sure both servers are running
- Check that `ALLOWED_ORIGINS` in `.env` includes `http://localhost:5173`

## Next Steps

**Task 1 ✅ Complete** - Project scaffolded with:
- FastAPI backend with health check and placeholder endpoints
- React frontend with routing and API client
- One-command dev start
- Design tokens and CSS architecture
- Test infrastructure

**Task 2** - Design system implementation:
- Typography and fonts
- Layout components
- Navigation
- Empty states

See `.kiro/specs/classicnative-site/tasks.md` for full roadmap.

## Kick API Integration

The site integrates with Kick.com for:
- **Live status** - Check if stream is live
- **Player embeds** - `https://player.kick.com/classicnative`
- **VOD metadata** - Fetch stream details

API documentation: https://github.com/KickEngineering/KickDevDocs

**Get Kick API Credentials:**
1. Go to https://kick.com (login required)
2. Navigate to Settings → Developer tab
3. Create a new app to receive Client ID and Secret
4. Add these to your `.env` file
