# 🚀 Quick Start Guide for GoHindi

This guide will help you get GoHindi running in under 10 minutes!

## Prerequisites Check

Before starting, make sure you have:
- ✅ Node.js 18+ installed (`node --version`)
- ✅ Python 3.11+ installed (`python3 --version`)
- ✅ PostgreSQL installed (`psql --version`)

## 5-Step Setup

### 1️⃣ Database (2 minutes)

```bash
# Create the database
createdb gohindi

# If you get "command not found", install PostgreSQL first
# Ubuntu: sudo apt-get install postgresql
# macOS: brew install postgresql
```

### 2️⃣ Backend (3 minutes)

```bash
cd backend

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Setup environment
cp .env.example .env
# Edit .env and update DATABASE_URL if needed

# Start server
uvicorn app.main:app --reload
```

Backend running at `http://localhost:8000` ✅

### 3️⃣ Frontend (3 minutes)

Open a **new terminal**:

```bash
cd frontend

# Install dependencies
npm install

# Setup environment
cp .env.example .env.local

# Start server
npm run dev
```

Frontend running at `http://localhost:3000` ✅

### 4️⃣ Test It! (2 minutes)

1. Open browser: `http://localhost:3000`
2. Click "Get Started"
3. Create account with any email (e.g., `test@test.com`)
4. Password: minimum 6 characters
5. You're in! Start writing Hindi.

### 5️⃣ Try Grammar Checking

Type this in the editor:
```
लड़की स्कूल गया
```

Click "Check Grammar" - it should suggest: **लड़की स्कूल गई** ✅

## Common Issues & Fixes

### "Database connection failed"
```bash
# Check if PostgreSQL is running
sudo service postgresql status

# Start it
sudo service postgresql start

# Verify database exists
psql -l | grep gohindi
```

### "Port 3000 already in use"
```bash
# Kill the process
lsof -ti:3000 | xargs kill -9

# Or use a different port
npm run dev -- -p 3001
```

### "Port 8000 already in use"
```bash
# Kill the process
lsof -ti:8000 | xargs kill -9
```

### "Module not found" errors
```bash
# Backend
cd backend
source venv/bin/activate
pip install -r requirements.txt

# Frontend
cd frontend
rm -rf node_modules package-lock.json
npm install
```

## Next Steps

- 📚 Read the full [README.md](README.md) for detailed documentation
- 🔧 Customize grammar rules in `backend/grammar_rules/rules.py`
- 🎨 Modify the UI in `frontend/app/` and `frontend/components/`
- 🚀 Deploy to production (Vercel + Railway/Fly.io)

## Test Examples

Try checking these in the editor:

1. **Subject-verb agreement:**
   - Input: `लड़की गया`
   - Should suggest: `लड़की गई`

2. **Plural agreement:**
   - Input: `लड़के खेल रहा है`
   - Should suggest: `लड़के खेल रहे हैं`

3. **Common spelling:**
   - Input: `विधालय`
   - Should suggest: `विद्यालय`

## Need Help?

- Check the [README.md](README.md) for detailed setup
- API docs: `http://localhost:8000/docs`
- Open an issue on GitHub

---

Happy coding! 🎉
