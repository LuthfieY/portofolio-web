# Product Requirements Document (PRD)
# Portfolio Website CMS

## 1. Overview

### 1.1 Product Name
Portfolio Website with Content Management System (CMS)

### 1.2 Product Description
A modern, responsive portfolio website built with React and Vite for the frontend and FastAPI for the backend. The application allows visitors to view portfolio projects and includes an admin panel for content management. It also features an AI-powered chatbot using n8n and RAG (Retrieval-Augmented Generation) with Qdrant vector database.

### 1.3 Target Users
- **Primary Users**: Visitors who want to view portfolio projects and learn about the portfolio owner
- **Admin Users**: Portfolio owner who manages content through the admin panel

---

## 2. Technology Stack

### 2.1 Frontend
- **Framework**: React 19.2.0 with Vite 7.2.4
- **Routing**: React Router DOM 7.11.0
- **Animations**: Framer Motion 12.23.28
- **Icons**: Lucide React 0.562.0
- **Styling**: Vanilla CSS

### 2.2 Backend
- **Framework**: FastAPI (Python)
- **Database**: MongoDB (async with Motor)
- **Vector Database**: Qdrant (for RAG)
- **Authentication**: JWT (OAuth2 with Password Bearer)

### 2.3 Infrastructure
- **Containerization**: Docker & Docker Compose
- **CI/CD**: Jenkins
- **Environments**: Local, Staging, Production

---

## 3. Features & Functional Requirements

### 3.1 Public Pages

#### 3.1.1 Home Page (`/`)
| Requirement ID | Description | Priority |
|----------------|-------------|----------|
| HOME-001 | Display hero section with introduction | High |
| HOME-002 | Show featured projects | High |
| HOME-003 | Provide navigation to other pages | High |
| HOME-004 | Responsive design for mobile/tablet/desktop | High |

#### 3.1.2 About Page (`/about`)
| Requirement ID | Description | Priority |
|----------------|-------------|----------|
| ABOUT-001 | Display personal information and biography | High |
| ABOUT-002 | Show skills and expertise | Medium |
| ABOUT-003 | Display experience/timeline | Medium |
| ABOUT-004 | Responsive layout | High |

#### 3.1.3 Projects Page (`/projects`)
| Requirement ID | Description | Priority |
|----------------|-------------|----------|
| PROJ-001 | List all portfolio projects | High |
| PROJ-002 | Display project cards with image, title, description | High |
| PROJ-003 | Show project tags/categories | Medium |
| PROJ-004 | Provide links to project URLs and GitHub repositories | High |
| PROJ-005 | Filter/categorize projects | Low |

### 3.2 Authentication

#### 3.2.1 Login Page (`/login`)
| Requirement ID | Description | Priority |
|----------------|-------------|----------|
| AUTH-001 | Provide username/password login form | High |
| AUTH-002 | Validate login credentials against backend | High |
| AUTH-003 | Store JWT token securely on successful login | High |
| AUTH-004 | Display error messages for invalid credentials | High |
| AUTH-005 | Redirect to admin page after successful login | High |

### 3.3 Admin Panel

#### 3.3.1 Admin Dashboard (`/admin`)
| Requirement ID | Description | Priority |
|----------------|-------------|----------|
| ADMIN-001 | Protected route - require authentication | High |
| ADMIN-002 | List all existing projects | High |
| ADMIN-003 | Add new project with form (title, description, category, image, URLs, tags) | High |
| ADMIN-004 | Edit existing project | High |
| ADMIN-005 | Delete project with confirmation | High |
| ADMIN-006 | Upload project images | High |
| ADMIN-007 | Sync projects to Qdrant vector database | Medium |

### 3.4 AI Chatbot

#### 3.4.1 N8N Chatbot Component
| Requirement ID | Description | Priority |
|----------------|-------------|----------|
| CHAT-001 | Display floating chatbot widget on all pages | Medium |
| CHAT-002 | Send user queries to n8n webhook | Medium |
| CHAT-003 | Display AI-generated responses | Medium |
| CHAT-004 | Use RAG to answer questions about portfolio | Medium |

### 3.5 Navigation

#### 3.5.1 Navbar Component
| Requirement ID | Description | Priority |
|----------------|-------------|----------|
| NAV-001 | Display navigation links (Home, About, Projects) | High |
| NAV-002 | Highlight active page in navigation | Medium |
| NAV-003 | Responsive mobile menu | High |

---

## 4. API Endpoints

### 4.1 Authentication Routes (`/api/auth`)

| Method | Endpoint | Description | Authentication |
|--------|----------|-------------|----------------|
| POST | `/api/auth/login` | Login and get JWT token | No |

### 4.2 Project Routes (`/api/project`)

| Method | Endpoint | Description | Authentication |
|--------|----------|-------------|----------------|
| GET | `/api/project/` | List all projects | No |
| GET | `/api/project/{id}` | Get single project by ID | No |
| POST | `/api/project/` | Create new project | Yes (JWT) |
| PUT | `/api/project/{id}` | Update existing project | Yes (JWT) |
| DELETE | `/api/project/{id}` | Delete project | Yes (JWT) |
| POST | `/api/project/sync-all` | Sync all projects to Qdrant | Yes (JWT) |

---

## 5. Data Models

### 5.1 Project Schema
```json
{
  "id": "string (ObjectId)",
  "title": "string (required)",
  "category": "string",
  "description": "string (required)",
  "image_url": "string",
  "project_url": ["string (array of URLs)"],
  "github_url": ["string (array of URLs)"],
  "tags": ["string (array)"]
}
```

### 5.2 User Schema
```json
{
  "username": "string",
  "hashed_password": "string"
}
```

### 5.3 Token Schema
```json
{
  "access_token": "string",
  "token_type": "bearer"
}
```

---

## 6. Non-Functional Requirements

### 6.1 Performance
| Requirement ID | Description | Priority |
|----------------|-------------|----------|
| PERF-001 | Page load time < 3 seconds | High |
| PERF-002 | API response time < 500ms | High |
| PERF-003 | Optimized images for fast loading | Medium |

### 6.2 Security
| Requirement ID | Description | Priority |
|----------------|-------------|----------|
| SEC-001 | OWASP Top 10 compliance | High |
| SEC-002 | JWT token expiration and refresh | High |
| SEC-003 | CORS configuration for allowed origins | High |
| SEC-004 | Secure password hashing (bcrypt) | High |
| SEC-005 | Protected admin routes | High |
| SEC-006 | Input validation and sanitization | High |

### 6.3 Accessibility
| Requirement ID | Description | Priority |
|----------------|-------------|----------|
| A11Y-001 | Semantic HTML structure | Medium |
| A11Y-002 | Keyboard navigation support | Medium |
| A11Y-003 | Alt text for images | Medium |

### 6.4 Responsiveness
| Requirement ID | Description | Priority |
|----------------|-------------|----------|
| RESP-001 | Mobile-first design | High |
| RESP-002 | Support for screens 320px to 1920px+ | High |
| RESP-003 | Touch-friendly UI elements | Medium |

---

## 7. User Flows

### 7.1 Visitor Flow
1. User lands on Home page
2. User can navigate to About or Projects page via Navbar
3. User can view project details on Projects page
4. User can interact with AI chatbot for questions
5. User can click project links to visit external URLs

### 7.2 Admin Flow
1. Admin navigates to `/login`
2. Admin enters username and password
3. On successful login, admin is redirected to `/admin`
4. Admin can:
   - View all projects
   - Add new project (fill form, upload image)
   - Edit existing project
   - Delete project
   - Sync projects to Qdrant
5. Admin logs out or token expires

---

## 8. Error Handling

### 8.1 Frontend Errors
| Error Code | Description | User Message |
|------------|-------------|--------------|
| 404 | Page not found | "Page Not Found" with link to home |
| 401 | Unauthorized | Redirect to login page |
| 500 | Server error | "Something went wrong. Please try again." |

### 8.2 API Errors
| Error Code | Description | Response |
|------------|-------------|----------|
| 400 | Bad Request | `{"detail": "Validation error message"}` |
| 401 | Unauthorized | `{"detail": "Incorrect username or password"}` |
| 404 | Not Found | `{"detail": "Project item {id} not found"}` |
| 500 | Internal Server Error | `{"detail": "Internal server error"}` |

---

## 9. Environment Configuration

### 9.1 Frontend Environment Variables
| Variable | Description |
|----------|-------------|
| `VITE_API_URL` | Backend API base URL |
| `VITE_N8N_WEBHOOK_URL` | N8N webhook URL for chatbot |

### 9.2 Backend Environment Variables
| Variable | Description |
|----------|-------------|
| `MONGODB_URL` | MongoDB connection string |
| `SECRET_KEY` | JWT secret key |
| `QDRANT_HOST` | Qdrant server host |
| `QDRANT_PORT` | Qdrant server port |

---

## 10. Deployment Environments

### 10.1 Local Development
- Frontend: `http://localhost:5173`
- Backend: `http://localhost:8000`
- MongoDB: Local or Docker
- Qdrant: Docker container

### 10.2 Staging
- URL: `staging.portofolio.luthfie.my.id`
- Docker Compose: `docker-compose.staging.yml`

### 10.3 Production
- URL: `portofolio.luthfie.my.id`
- Docker Compose: `docker-compose.prod.yml`

---

## 11. Test Scenarios for TestSprite

### 11.1 Frontend Tests
| Test ID | Scenario | Expected Result |
|---------|----------|-----------------|
| FE-001 | Navigate to Home page | Home page loads successfully |
| FE-002 | Navigate to About page | About page loads successfully |
| FE-003 | Navigate to Projects page | Projects page loads with project cards |
| FE-004 | Navigate to 404 page | NotFound page displays |
| FE-005 | Open chatbot widget | Chatbot opens and is interactive |
| FE-006 | Login with valid credentials | Redirects to admin page |
| FE-007 | Login with invalid credentials | Error message displays |
| FE-008 | Access admin without auth | Redirects to login |
| FE-009 | Create new project (admin) | Project is created and listed |
| FE-010 | Edit project (admin) | Project is updated |
| FE-011 | Delete project (admin) | Project is removed from list |

### 11.2 Backend Tests
| Test ID | Scenario | Expected Result |
|---------|----------|-----------------|
| BE-001 | GET /api/project/ | Returns list of projects |
| BE-002 | GET /api/project/{id} | Returns single project |
| BE-003 | POST /api/auth/login (valid) | Returns JWT token |
| BE-004 | POST /api/auth/login (invalid) | Returns 401 error |
| BE-005 | POST /api/project/ (authenticated) | Creates new project |
| BE-006 | POST /api/project/ (unauthenticated) | Returns 401 error |
| BE-007 | PUT /api/project/{id} (authenticated) | Updates project |
| BE-008 | DELETE /api/project/{id} (authenticated) | Deletes project |

---

## 12. Version History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0.0 | 2026-02-02 | AI Assistant | Initial PRD creation |
