---
description: Run the full development stack with Docker
---

# Running Development Stack

// turbo-all

1. Navigate to project root:
```bash
cd d:\Project\portofolio-web
```

2. Start all services:
```bash
docker compose up -d
```

3. Check service status:
```bash
docker compose ps
```

4. View backend logs:
```bash
docker compose logs -f portfolio-backend
```

## Service URLs
- Frontend: http://localhost:80
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- n8n: http://localhost:5678
- Qdrant: http://localhost:6334

## Stopping Services
```bash
docker compose down
```

## Rebuilding After Code Changes
```bash
docker compose up -d --build
```
