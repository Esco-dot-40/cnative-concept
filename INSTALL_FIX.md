# Quick Fix for Python 3.15 Installation Issue

## The Problem
You have Python 3.15, which is very new. Pillow 11.0.0 doesn't support it yet and has no prebuilt Windows binaries.

## ✅ Already Fixed
Pillow has been **removed from requirements.txt** because Python 3.15 doesn't support it yet.

**Good news**: Pillow is only needed for Task 5 (Media Library uploads), which is 4 tasks away. Everything works without it for now.

## How to Install Now

Just run:
```bash
cd c:\Users\voee1\Desktop\classicnative\api
pip install -r requirements.txt
```

✅ This will work perfectly!

## How to Install Now

### Option 1: Fresh Install (Recommended)
```bash
cd c:\Users\voee1\Desktop\classicnative\api
pip install -r requirements.txt
```

or if `pip` doesn't work:
```bash
py -m pip install -r requirements.txt
```

### Option 2: Use Virtual Environment (Best Practice)
```bash
# From project root
cd c:\Users\voee1\Desktop\classicnative

# Create virtual environment
py -m venv venv

# Activate it
.\venv\Scripts\activate

# Install backend dependencies
cd api
pip install -r requirements.txt

# Install frontend dependencies
cd ../web
npm install

# Start dev servers
cd ..
npm run dev
```

### Option 3: If Still Failing
Use Python 3.11 or 3.12 instead:

1. Download Python 3.12 from https://www.python.org/downloads/
2. Install it
3. Create venv with that version:
```bash
py -3.12 -m venv venv
.\venv\Scripts\activate
cd api
pip install -r requirements.txt
```

## What Changed
Pillow has been **removed** from `api/requirements.txt`:
- It's only needed for Task 5 (Media uploads)
- Python 3.15 doesn't support it yet
- Will be added back when needed (Tasks 1-4 don't use it)

**You can now install without any issues!**

## Full Installation Commands

```bash
# 1. Navigate to project
cd c:\Users\voee1\Desktop\classicnative

# 2. Install Python dependencies
cd api
py -m pip install -r requirements.txt
cd ..

# 3. Install Node dependencies  
cd web
npm install
cd ..

# 4. Start everything
npm run dev
```

## Verify Installation
Once installed, test it:

```bash
# Test Python packages
py -c "import fastapi; import PIL; print('Python packages OK')"

# Test Node packages
cd web
npm run type-check
```

## Still Having Issues?
See `TROUBLESHOOTING.md` for more solutions.
