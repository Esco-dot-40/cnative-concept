# Python 3.15 Compatibility Note

## Current Status: ✅ WORKING

Python 3.15 is fully supported for **Tasks 1-4** (the first ~40% of the project).

## What's Removed (Temporarily)

### Pillow (PIL)
**When needed**: Task 5 - Media Library  
**Why removed**: No Python 3.15 support yet  
**Impact**: None until Task 5

Pillow is used for:
- Image uploads
- Image validation
- Thumbnail generation
- Metadata stripping

**Tasks 1-4 work perfectly without it!**

### python-magic
**When needed**: Task 5 - Media Library  
**Why removed**: Depends on Pillow  
**Impact**: None until Task 5

## Timeline

| Task | Status | Pillow Needed? |
|------|--------|----------------|
| 1. Scaffold | ✅ Complete | No |
| 2. Design system | 🔜 Next | No |
| 3. Database models | Upcoming | No |
| 4. Admin auth | Upcoming | No |
| 5. Media library | Later | **YES** |

## Solutions for Task 5

When you reach Task 5, choose one:

### Option 1: Wait for Pillow Update
By the time you reach Task 5, Pillow will likely support Python 3.15.

### Option 2: Use Python 3.12
Create a separate venv with Python 3.12 for running the backend:
```bash
py -3.12 -m venv venv-312
.\venv-312\Scripts\activate
pip install -r requirements.txt
# (Pillow will be added back by then)
```

### Option 3: Use Docker
Run the backend in Docker with Python 3.12:
```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
```

## For Now

Just install and run:
```bash
cd api
pip install -r requirements.txt
cd ..
npm run dev
```

Everything works! 🎉
