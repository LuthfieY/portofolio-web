# Security Requirements & OWASP Top 10 Compliance

> All code changes must adhere to these security requirements.

## OWASP Top 10 (2021) Compliance Checklist

### A01:2021 - Broken Access Control

**Requirements:**
- [ ] All protected endpoints use `Depends(get_current_user)`
- [ ] Verify user ownership before modifying/deleting resources
- [ ] Deny access by default, require explicit grants
- [ ] Implement rate limiting on sensitive endpoints

**Current Status:**
- ✅ JWT-based authentication implemented
- ✅ Protected routes for project CRUD operations
- ⚠️ No ownership verification (single admin user currently)
- ❌ Rate limiting not implemented

**Action Items:**
```python
# Example: Add rate limiting with slowapi
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter

@app.post("/api/auth/login")
@limiter.limit("5/minute")
async def login(...):
```

---

### A02:2021 - Cryptographic Failures

**Requirements:**
- [ ] Use strong, unique SECRET_KEY (min 256-bit)
- [ ] Use secure password hashing (bcrypt with proper cost)
- [ ] Transmit data only over HTTPS in production
- [ ] Never log sensitive data (passwords, tokens)

**Current Status:**
- ⚠️ Default SECRET_KEY in code (must use env variable)
- ✅ bcrypt password hashing implemented
- ✅ HTTPS configured via Nginx/Cloudflare
- ⚠️ Need to audit logging for sensitive data

**Action Items:**
```python
# CRITICAL: Always use environment variable for SECRET_KEY
SECRET_KEY = os.getenv("SECRET_KEY")
if not SECRET_KEY or len(SECRET_KEY) < 32:
    raise ValueError("SECRET_KEY must be set and at least 32 characters")
```

---

### A03:2021 - Injection

**Requirements:**
- [ ] Use parameterized queries/ORM methods
- [ ] Validate and sanitize all user inputs
- [ ] Escape output in templates
- [ ] Avoid dynamic file paths from user input

**Current Status:**
- ✅ MongoDB operations use document-based queries
- ✅ Pydantic validation on request bodies
- ⚠️ File upload filename sanitization needed
- ⚠️ ObjectId validation can be improved

**Action Items:**
```python
# Sanitize uploaded filenames
import re
from uuid import uuid4

def sanitize_filename(filename: str) -> str:
    # Remove path traversal
    filename = os.path.basename(filename)
    # Keep only safe characters
    name, ext = os.path.splitext(filename)
    safe_name = re.sub(r'[^a-zA-Z0-9_-]', '', name)
    return f"{safe_name}_{uuid4().hex[:8]}{ext}"
```

---

### A04:2021 - Insecure Design

**Requirements:**
- [ ] Implement defense in depth
- [ ] Use secure defaults
- [ ] Limit resource allocation (file size, request size)
- [ ] Implement proper error handling without exposing internals

**Current Status:**
- ⚠️ No file size limits on uploads
- ⚠️ Generic exception handling exposes details
- ✅ CORS restricted to known origins

**Action Items:**
```python
# Add file size limit
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB

@router.post("/")
async def upload_file(image: UploadFile = File(...)):
    # Check file size
    contents = await image.read()
    if len(contents) > MAX_FILE_SIZE:
        raise HTTPException(400, "File too large (max 5MB)")
    await image.seek(0)  # Reset after reading
```

---

### A05:2021 - Security Misconfiguration

**Requirements:**
- [ ] Remove default credentials
- [ ] Disable unnecessary features/endpoints
- [ ] Keep dependencies updated
- [ ] Configure security headers

**Current Status:**
- ⚠️ Default SECRET_KEY exists in code
- ⚠️ Debug mode status unknown in production
- ⚠️ Security headers not configured in app

**Action Items:**
```python
# Add security headers middleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware

app.add_middleware(
    TrustedHostMiddleware, 
    allowed_hosts=["portofolio.luthfie.my.id", "staging.portofolio.luthfie.my.id"]
)

# Add additional security headers via middleware
@app.middleware("http")
async def add_security_headers(request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    return response
```

---

### A06:2021 - Vulnerable and Outdated Components

**Requirements:**
- [ ] Maintain updated dependency list
- [ ] Regular security audits of dependencies
- [ ] Use only necessary packages
- [ ] Monitor for CVEs

**Action Items:**
```bash
# Check Python dependencies for vulnerabilities
pip install safety
safety check -r requirements.txt

# Check npm dependencies
npm audit

# Keep dependencies updated
pip-compile --upgrade requirements.in
npm update
```

---

### A07:2021 - Identification and Authentication Failures

**Requirements:**
- [ ] Implement proper password policies
- [ ] Secure credential storage
- [ ] Protect against brute force attacks
- [ ] Use secure session management

**Current Status:**
- ✅ bcrypt for password hashing
- ✅ JWT with expiration
- ❌ No password complexity requirements
- ❌ No brute force protection

**Action Items:**
```python
# Password validation
import re

def validate_password(password: str) -> bool:
    """Require min 8 chars, uppercase, lowercase, number, special char"""
    if len(password) < 8:
        return False
    if not re.search(r'[A-Z]', password):
        return False
    if not re.search(r'[a-z]', password):
        return False
    if not re.search(r'\d', password):
        return False
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        return False
    return True
```

---

### A08:2021 - Software and Data Integrity Failures

**Requirements:**
- [ ] Verify integrity of dependencies
- [ ] Use signed commits/releases
- [ ] Validate uploaded files

**Current Status:**
- ⚠️ No file integrity verification beyond MIME type
- ✅ Docker images from official sources

---

### A09:2021 - Security Logging and Monitoring Failures

**Requirements:**
- [ ] Log authentication events
- [ ] Log access control failures
- [ ] Detect suspicious activity
- [ ] Secure log storage

**Current Status:**
- ⚠️ Basic print statements only
- ❌ No structured logging
- ❌ No monitoring solution

**Action Items:**
```python
import logging
from datetime import datetime

# Configure structured logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Log security events
@router.post("/login")
async def login(form_data: ...):
    user = await authenticate(form_data.username, form_data.password)
    if not user:
        logger.warning(f"Failed login attempt for user: {form_data.username}")
        raise HTTPException(401, "Invalid credentials")
    logger.info(f"Successful login: {form_data.username}")
```

---

### A10:2021 - Server-Side Request Forgery (SSRF)

**Requirements:**
- [ ] Validate and sanitize all URLs
- [ ] Disable unnecessary URL schemes
- [ ] Use allowlists for external services

**Current Status:**
- ✅ No user-provided URLs fetched server-side
- ⚠️ Qdrant/MongoDB URLs from env (trusted)

---

## Priority Security Tasks

### High Priority (Implement Immediately)
1. **Remove default SECRET_KEY** - Enforce env variable requirement
2. **Add rate limiting** - Protect login endpoint
3. **Sanitize file uploads** - Prevent path traversal

### Medium Priority (Next Sprint)
1. Add structured logging
2. Implement password complexity requirements
3. Add file size limits

### Low Priority (Backlog)
1. Security header middleware
2. Dependency vulnerability scanning CI
3. Account lockout after failed attempts

---

## Security Review Checklist for PRs

Before merging any code:
- [ ] No hardcoded secrets or API keys
- [ ] Input validation on all user inputs
- [ ] Authentication on protected endpoints
- [ ] Error messages don't expose internals
- [ ] File operations sanitize paths
- [ ] No SQL/NoSQL injection vectors
- [ ] Logging doesn't include sensitive data
