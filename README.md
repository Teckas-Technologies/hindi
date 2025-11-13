# GoHindi (गोहिंदी) 🇮🇳

**AI-Powered Hindi Grammar and Spelling Checker**

GoHindi is a web-based SaaS application that helps 600M+ Hindi speakers write better Hindi with real-time grammar, spelling, and style suggestions - similar to Grammarly but specifically built for the Hindi language.

## 🌟 Key Features

- ✅ **Real-time Grammar Checking**: Detects subject-verb agreement, tense errors, gender agreement, and more
- ✅ **Spelling Correction**: Catches matra errors, conjunct mistakes, and common typos
- ✅ **Hinglish to Hindi**: Type "namaste" → get "नमस्ते" with smart transliteration
- ✅ **Style Suggestions**: Formal vs informal tone, clarity improvements
- ✅ **Educational Tooltips**: Learn Hindi grammar rules as you write

## 🚀 Tech Stack

### Frontend
- Next.js 14 (App Router)
- React 18 + TypeScript
- Tailwind CSS + shadcn/ui
- TipTap Editor
- Zustand for state management

### Backend
- Python 3.11+ with FastAPI
- PostgreSQL database
- Redis for caching
- JWT authentication

### AI/NLP
- Rule-based grammar engine
- iNLTK library for Hindi NLP
- Stanza (Stanford NLP)
- Custom transliteration engine

## 📦 Project Structure

```
hindi/
├── frontend/                      # Next.js application
│   ├── app/
│   │   ├── page.tsx              # Landing page
│   │   ├── editor/page.tsx       # Main editor
│   │   ├── login/page.tsx        # Login page
│   │   ├── signup/page.tsx       # Signup page
│   │   └── pricing/page.tsx      # Pricing page
│   ├── components/
│   │   └── Editor/
│   │       └── TextEditor.tsx    # TipTap editor with grammar check
│   ├── lib/
│   │   ├── api.ts                # API client
│   │   ├── auth-store.ts         # Zustand auth store
│   │   └── utils.ts              # Utilities
│   ├── types/
│   │   └── index.ts              # TypeScript types
│   └── package.json
│
├── backend/                       # FastAPI application
│   ├── app/
│   │   ├── routes/
│   │   │   ├── auth.py           # Authentication endpoints
│   │   │   ├── check.py          # Grammar checking endpoints
│   │   │   ├── transliterate.py  # Transliteration endpoints
│   │   │   └── documents.py      # Document management
│   │   ├── services/
│   │   │   ├── auth.py           # Auth service (JWT)
│   │   │   ├── grammar_checker.py# Grammar checker service
│   │   │   └── transliterator.py # Transliteration service
│   │   ├── models/
│   │   │   ├── user.py           # User model
│   │   │   ├── document.py       # Document model
│   │   │   ├── correction.py     # Correction model
│   │   │   └── subscription.py   # Subscription model
│   │   ├── database/
│   │   │   └── connection.py     # Database setup
│   │   ├── config.py             # App configuration
│   │   ├── schemas.py            # Pydantic schemas
│   │   └── main.py               # FastAPI app entry
│   ├── grammar_rules/
│   │   └── rules.py              # 5 grammar rules
│   └── requirements.txt
│
└── README.md
```

## 🛠️ Setup Instructions

### Prerequisites
- Node.js 18+ and npm/yarn
- Python 3.11+
- PostgreSQL 14+
- Git

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd hindi
```

### Step 2: Database Setup

```bash
# Install PostgreSQL if not already installed
# On Ubuntu/Debian:
sudo apt-get install postgresql postgresql-contrib

# On macOS:
brew install postgresql

# Create database
createdb gohindi

# Update backend/.env with your database URL
# DATABASE_URL=postgresql://username:password@localhost:5432/gohindi
```

### Step 3: Backend Setup

```bash
cd backend

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment variables
cp .env.example .env

# Edit .env and update:
# - DATABASE_URL with your PostgreSQL credentials
# - SECRET_KEY with a secure random string

# Start the backend server
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The backend API will be available at `http://localhost:8000`
API documentation will be available at `http://localhost:8000/docs`

### Step 4: Frontend Setup

```bash
# Open a new terminal
cd frontend

# Install dependencies
npm install

# Copy environment variables
cp .env.example .env.local

# The default settings should work:
# NEXT_PUBLIC_API_URL=http://localhost:8000

# Start the development server
npm run dev
```

The frontend will be available at `http://localhost:3000`

### Step 5: Test the Application

1. Open `http://localhost:3000` in your browser
2. Click "Get Started" to create a new account
3. Sign up with your email and password
4. You'll be redirected to the editor
5. Start writing in Hindi and click "Check Grammar"!

### Common Issues

**Database connection error:**
- Make sure PostgreSQL is running: `sudo service postgresql start`
- Verify your DATABASE_URL in backend/.env
- Check PostgreSQL logs: `tail -f /var/log/postgresql/postgresql-*.log`

**Port already in use:**
- Frontend (3000): `lsof -ti:3000 | xargs kill -9`
- Backend (8000): `lsof -ti:8000 | xargs kill -9`

**Module not found errors:**
- Backend: Make sure virtual environment is activated
- Frontend: Delete node_modules and run `npm install` again

## 🎯 MVP Features (Phase 1)

- [x] Project setup and structure
- [x] User authentication (signup/login with JWT)
- [x] Text editor with Devanagari support (TipTap)
- [x] Grammar checking (5 core rules implemented)
  - [x] Subject-verb gender agreement
  - [x] Plural agreement
  - [x] Common spelling mistakes
  - [x] Tense consistency
  - [x] Case marker errors
- [x] Basic spelling correction
- [x] Hinglish to Hindi transliteration
- [x] Error highlighting and suggestions
- [x] Free tier (500 words/month tracking)
- [x] Responsive design
- [ ] Payment integration (Razorpay) - Coming soon
- [ ] Document saving and management - Coming soon

## 💰 Pricing

- **Free**: 500 words/month, basic features
- **Pro** (₹99/month): Unlimited words, all features
- **Premium** (₹199/month): Pro + API access + team features

## 🤝 Contributing

This is a commercial SaaS product. For inquiries, contact [your-email@example.com]

## 📄 License

Proprietary - All rights reserved

## 🔗 Links

- Landing Page: [Coming Soon]
- Documentation: [Coming Soon]
- API Docs: `http://localhost:8000/docs` (after setup)

---

Built with ❤️ for Hindi speakers worldwide
