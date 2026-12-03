# Troubleshooting Guide

## Python 3.15 and Pillow Installation Issues

### Problem
Python 3.15 is very new and Pillow (image processing library) doesn't support it yet.

### ✅ Solution Applied
**Pillow has been removed from requirements.txt** for now. It's only needed for Task 5 (Media Library), which is several tasks away.

The project will work perfectly for Tasks 1-4 without it.

### Installation Now Works
```bash
cd api
pip install -r requirements.txt
```

### When You Reach Task 5
By the time you implement Task 5 (Media Library), either:
1. Pillow will support Python 3.15, or
2. You can use Python 3.11/3.12 for that task

### Alternative: Use Python 3.11 or 3.12 Now

If you want full compatibility now:

1. Install Python 3.12 from https://www.python.org/downloads/
2. Create venv with that version:
```bash
py -3.12 -m venv venv
.\venv\Scripts\activate
cd api
pip install -r requirements.txt
```

### What's Removed
- `pillow` and `python-magic` (image processing)
- These are ONLY needed for Task 5: Media uploads
- Everything else works perfectly without them

## Other Common Issues

### "pip not found"
**Windows**:
```bash
py -m pip install -r requirements.txt
```

**Mac/Linux**:
```bash
python3 -m pip install -r requirements.txt
```

### "node not found"
Install Node.js from https://nodejs.org/ and restart your terminal.

### Port Already in Use

**Backend (8000)**:
```bash
# Find and kill process
netstat -ano | findstr :8000
taskkill /PID <process_id> /F
```

**Frontend (5173)**:
```bash
# Find and kill process
netstat -ano | findstr :5173
taskkill /PID <process_id> /F
```

### Virtual Environment Recommended

Always use a virtual environment for Python projects:

**Windows**:
```bash
# Create
py -m venv venv

# Activate
.\venv\Scripts\activate

# Install
cd api
pip install -r requirements.txt
```

**Mac/Linux**:
```bash
# Create
python3 -m venv venv

# Activate
source venv/bin/activate

# Install
cd api
pip install -r requirements.txt
```

### CORS Errors

Make sure both servers are running:
- Frontend: http://localhost:5173
- Backend: http://localhost:8000

Check `.env` file has:
```
ALLOWED_ORIGINS=http://localhost:5173,https://classicnative.com
```

### Database Locked

SQLite can lock if multiple processes access it. Make sure only one backend server is running:
```bash
# Kill all Python processes (careful!)
taskkill /F /IM python.exe

# Or restart your machine
```

## Development Environment Setup

### Recommended Setup
1. **Python**: 3.11 or 3.12 (not 3.15)
2. **Node.js**: 20 LTS or 22 LTS
3. **Editor**: VS Code with extensions:
   - Python
   - ESLint
   - Prettier
   - Vite

### Quick Health Check

After installation, verify everything works:

**Test Backend**:
```bash
cd api
# Start server
uvicorn app.main:app --reload

# In another terminal
curl http://localhost:8000/api/health
```

Expected response:
```json
{
  "status": "healthy",
  "version": "1.0.0",
  "environment": "development"
}
```

**Test Frontend**:
```bash
cd web
npm run dev
# Open http://localhost:5173
```

You should see "ClassicNative" homepage.

**Run Tests**:
```bash
# Backend
cd api
pytest

# Frontend  
cd web
npm test
```

## Still Having Issues?

1. Check you're in the right directory
2. Restart your terminal
3. Try a fresh clone/install
4. Check firewall/antivirus isn't blocking Python or Node
5. Make sure you have admin rights for installing packages

## Contact

If you're still stuck, provide:
- Python version: `py --version`
- Node version: `node --version`
- Operating system
- Full error message
