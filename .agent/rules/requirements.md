# Project Requirements

> Technical and functional requirements for the Portfolio CMS project.

## Functional Requirements

### FR1: Portfolio Management
- **FR1.1**: Admin can create, read, update, delete portfolio projects
- **FR1.2**: Each project has: title, category, description, image, URLs, tags
- **FR1.3**: Projects are displayed on public portfolio page
- **FR1.4**: Projects are searchable via AI chatbot (RAG)

### FR2: Authentication
- **FR2.1**: Admin login with username/password
- **FR2.2**: JWT-based session management
- **FR2.3**: Protected admin routes require authentication
- **FR2.4**: Token expires after 30 minutes of inactivity

### FR3: Image Management
- **FR3.1**: Upload project images
- **FR3.2**: Images stored on server filesystem
- **FR3.3**: Serve images via static file route

### FR4: AI Chatbot (RAG)
- **FR4.1**: Sync project data to Qdrant vector database
- **FR4.2**: Use Google Gemini for embeddings
- **FR4.3**: n8n workflow handles chat interactions
- **FR4.4**: Chatbot can answer questions about portfolio projects

---

## Non-Functional Requirements

### NFR1: Security
- **NFR1.1**: Follow OWASP Top 10 guidelines (see SECURITY.md)
- **NFR1.2**: HTTPS in production
- **NFR1.3**: Secure password storage (bcrypt)
- **NFR1.4**: Input validation on all endpoints

### NFR2: Performance
- **NFR2.1**: Page load < 3 seconds
- **NFR2.2**: API response < 500ms for standard operations
- **NFR2.3**: Image optimization for web

### NFR3: Availability
- **NFR3.1**: Docker containerized for easy deployment
- **NFR3.2**: Health check endpoints
- **NFR3.3**: Graceful error handling

### NFR4: Maintainability
- **NFR4.1**: Modular code structure
- **NFR4.2**: Environment-based configuration
- **NFR4.3**: Clear documentation

---

## Technical Specifications

### Backend Stack
| Component | Technology | Version |
|-----------|------------|---------|
| Framework | FastAPI | Latest |
| Language | Python | 3.11+ |
| Database | MongoDB | Latest |
| Vector DB | Qdrant | Latest |
| Auth | python-jose, passlib | Latest |

### Frontend Stack
| Component | Technology | Version |
|-----------|------------|---------|
| Framework | React | 18+ |
| Build Tool | Vite | 5+ |
| Styling | CSS | - |

### Infrastructure
| Component | Technology |
|-----------|------------|
| Container | Docker |
| Orchestration | Docker Compose |
| Proxy | Nginx |
| CDN/SSL | Cloudflare |

---

## API Endpoints

### Authentication
| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/api/auth/login` | No | Login with credentials |

### Projects
| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| GET | `/api/project/` | No | List all projects |
| GET | `/api/project/{id}` | No | Get single project |
| POST | `/api/project/` | Yes | Create project |
| PUT | `/api/project/{id}` | Yes | Update project |
| DELETE | `/api/project/{id}` | Yes | Delete project |
| POST | `/api/project/sync-all` | Yes | Sync to Qdrant |

---

## Environment Requirements

### Development
```env
# Backend (.env)
SECRET_KEY=<random-32-char-string>
MONGODB_URL=mongodb://mongodb:27017
QDRANT_URL=http://qdrant:6333
GOOGLE_API_KEY=<your-gemini-api-key>

# Frontend (.env)
VITE_API_URL=http://localhost:8000
VITE_N8N_WEBHOOK_URL=http://localhost:5678/webhook/chat
```

### Production
- Use strong, unique SECRET_KEY
- Use managed MongoDB or secure self-hosted
- Enable HTTPS only
- Set appropriate CORS origins

---

## Deployment Environments

| Environment | Domain | Purpose |
|-------------|--------|---------|
| Local | localhost | Development |
| Staging | staging.portofolio.luthfie.my.id | Testing |
| Production | portofolio.luthfie.my.id | Live |
