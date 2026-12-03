# Manual Setup Guide - Run These Commands

## ✅ Python Dependencies - DONE!

You've already completed this step. Great! All Python packages are installed.

## 🔄 Next Steps - Run These Commands

Open a **new PowerShell or Command Prompt** window and run these commands:

### 1. Install Frontend Dependencies

```bash
cd c:\Users\voee1\Desktop\classicnative\web
npm install
```

This will install React, Vite, TypeScript, and all frontend dependencies (~30 seconds).

### 2. Test the Backend

Open a new terminal and start the API server:

```bash
cd c:\Users\voee1\Desktop\classicnative

# Activate your venv
.\api\venv\Scripts\activate

# Start the API server
cd api
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

**Test it**: Open http://localhost:8000/api/health in your browser.  
You should see: `{"status":"healthy","version":"1.0.0",...}`

### 3. Test the Frontend

Open **another new terminal** and start the frontend:

```bash
cd c:\Users\voee1\Desktop\classicnative\web
npm run dev
```

You should see:
```
  VITE v6.0.1  ready in XXX ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
  ➜  press h + enter to show help
```

**Test it**: Open http://localhost:5173 in your browser.  
You should see the ClassicNative homepage!

### 4. Run Tests

#### Backend Tests
```bash
cd c:\Users\voee1\Desktop\classicnative\api
# Make sure venv is activated
pytest
```

Expected output:
```
collected 2 items

tests/test_health.py ..                        [100%]

====== 2 passed in 0.XX s ======
```

#### Frontend Tests (when you add them)
```bash
cd c:\Users\voee1\Desktop\classicnative\web
npm test
```

## 🚀 Daily Development Workflow

Once everything is installed, start both servers with one command:

```bash
cd c:\Users\voee1\Desktop\classicnative\web
npm run dev
```

This will:
1. Start the FastAPI backend on port 8000
2. Start the Vite frontend on port 5173
3. Both will auto-reload when you save files

**Note**: Make sure your Python venv is activated first!

## 📁 Project URLs

Once running:
- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/api/docs
- **Health Check**: http://localhost:8000/api/health

## ✅ Verification Checklist

After setup, verify:

- [ ] API health check returns `{"status":"healthy"}`
- [ ] Frontend shows "ClassicNative" homepage
- [ ] Backend tests pass (2 tests)
- [ ] No errors in either terminal
- [ ] Both servers auto-reload when you edit files

## 🐛 If Something Goes Wrong

### Port Already in Use

**Backend (8000)**:
```bash
netstat -ano | findstr :8000
taskkill /PID <process_id> /F
```

**Frontend (5173)**:
```bash
netstat -ano | findstr :5173
taskkill /PID <process_id> /F
```

### Virtual Environment Issues

Make sure venv is activated (you should see `(venv)` in your prompt):
```bash
cd c:\Users\voee1\Desktop\classicnative\api
.\venv\Scripts\activate
```

### Module Not Found

If you see "ModuleNotFoundError", reinstall:
```bash
cd c:\Users\voee1\Desktop\classicnative\api
pip install -r requirements.txt
```

### CORS Errors

Make sure both servers are running and check `.env` has:
```
ALLOWED_ORIGINS=http://localhost:5173,https://classicnative.com
```

## 🎯 Ready for Task 2!

Once you see:
- ✅ Backend running on port 8000
- ✅ Frontend running on port 5173
- ✅ Tests passing
- ✅ Homepage displaying

You're ready to implement **Task 2: Design tokens, fonts, layout, navigation, empty states**!

## Need Help?

See `TROUBLESHOOTING.md` for common issues and solutions.
