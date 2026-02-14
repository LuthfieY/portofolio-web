---
description: Security checklist before deploying
---

# Security Checklist

Before any deployment, verify:

## Environment Variables
- [ ] SECRET_KEY is set and is a strong random value (min 32 chars)
- [ ] No API keys in committed code
- [ ] Production .env is not in version control

## Code Review
- [ ] All user inputs are validated with Pydantic
- [ ] Protected endpoints use `Depends(get_current_user)`
- [ ] File uploads are sanitized
- [ ] No debug logs expose sensitive data

## CORS
- [ ] Only production domains in CORS allow_origins
- [ ] No wildcard (*) origins in production

## Dependencies
Run security audit:
```bash
# Python
cd backend
pip install safety
safety check -r requirements.txt

# JavaScript
cd ..
npm audit
```

## OWASP Top 10
Review security.md for compliance status.

---

## TestSprite API Testing (Backend)

After completing the manual checks above, run TestSprite to verify API security:

1. Bootstrap TestSprite for backend testing on port 8000
2. Generate backend test plan focusing on:
   - Authentication bypass attempts
   - Unauthorized access to protected endpoints  
   - Input validation
3. Execute tests and analyze results

The agent should use:
- `mcp_TestSprite_testsprite_bootstrap` with type=backend, localPort=8000
- `mcp_TestSprite_testsprite_generate_backend_test_plan`
- `mcp_TestSprite_testsprite_generate_code_and_execute` with security focus

---

## TestSprite UI Testing (Frontend)

Run frontend tests to verify UI security and functionality:

1. Bootstrap TestSprite for frontend testing on port 80 (or 5173 for dev)
2. Generate frontend test plan with needLogin=true focusing on:
   - Login form validation
   - Protected route access
   - Session handling
   - XSS prevention in inputs
3. Execute tests and analyze results
4. Generate combined security + test report

The agent should use:
- `mcp_TestSprite_testsprite_bootstrap` with type=frontend, localPort=80
- `mcp_TestSprite_testsprite_generate_frontend_test_plan` with needLogin=true
- `mcp_TestSprite_testsprite_generate_code_and_execute`