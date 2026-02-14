# Agent Guidelines for Portfolio CMS Project

> This document provides context and guidelines for AI agents working on this codebase.

## Project Overview

A personal portfolio website with CMS capabilities, featuring:
- **Frontend**: React + Vite (JavaScript)
- **Backend**: FastAPI (Python)
- **Database**: MongoDB
- **Vector DB**: Qdrant (for RAG/AI chatbot)
- **Automation**: n8n workflow automation
- **Deployment**: Docker Compose with local, staging/production configs

## Architecture

```
portofolio-web/
├── src/                    # React frontend
│   ├── components/         # Reusable UI components
│   ├── pages/              # Page components
│   └── services/           # API service layer
├── backend/                # FastAPI backend
│   ├── routes/             # API route handlers
│   ├── models.py           # Pydantic schemas
│   ├── auth.py             # Authentication logic
│   ├── database.py         # MongoDB connection
│   └── rag_utils.py        # Qdrant/RAG integration
└── docker-compose*.yml     # Deployment configurations
```

## Key Conventions

### Backend (Python/FastAPI)
- Use **Pydantic** for request/response validation
- Use **async/await** for database operations
- JWT tokens for authentication
- Route files in `backend/routes/`
- All environment variables in `.env` files

### Frontend (React/Vite)
- Functional components with hooks
- CSS files in same directory as components
- API calls through `services/api.js`
- Environment variables prefixed with `VITE_`

### Database
- MongoDB for persistent data
- Qdrant for vector embeddings (RAG)
- Google Gemini for text embeddings

## Security Requirements

**CRITICAL**: All changes must follow OWASP Top 10 best practices. See [SECURITY.md](./SECURITY.md) for details.

### Authentication
- JWT-based authentication with secure secret keys
- Password hashing with bcrypt (via passlib)
- Token expiration: 30 minutes (configurable)

### Input Validation
- Always use Pydantic models for request validation
- Sanitize user inputs before database operations
- Validate file uploads (type, size)

### API Security
- Protected routes must use `Depends(get_current_user)`
- CORS configured for specific origins only
- No sensitive data in error messages

## Common Tasks

### Adding a New API Endpoint
1. Create/update route file in `backend/routes/`
2. Add Pydantic models in `models.py` if needed
3. Register router in `main.py`
4. Add authentication if endpoint modifies data

### Adding a New Page (Frontend)
1. Create component in `src/pages/`
2. Add route in `App.jsx`
3. Update navigation if needed

### Running Locally
```bash
# Frontend
npm install && npm run dev

# Backend
cd backend
pip install -r requirements.txt
uvicorn main:app --reload

# Full stack with Docker
docker compose up -d
```

## Environment Variables

### Backend (.env)
- `SECRET_KEY` - JWT signing key (REQUIRED, use strong random value)
- `MONGODB_URL` - MongoDB connection string
- `QDRANT_URL` - Qdrant server URL
- `GOOGLE_API_KEY` - Gemini API key for embeddings

### Frontend (.env)
- `VITE_API_URL` - Backend API URL
- `VITE_N8N_WEBHOOK_URL` - n8n webhook for chatbot

## Testing

### Manual Testing
- Test authentication flows with real credentials
- Verify CRUD operations on projects
- Check image upload functionality

### API Testing
- Use FastAPI's built-in `/docs` for interactive testing
- Verify JWT token validation
- Test error handling scenarios

## Do NOT

- Expose SECRET_KEY or API keys in code
- Use `allow_origins=["*"]` in CORS
- Skip input validation on any endpoint
- Store passwords in plain text
- Trust client-side validation alone
- Make database queries without authentication checks on protected resources
