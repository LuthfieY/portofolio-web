---
description: Deploy to staging environment
---

# Deploy to Staging

1. Ensure all changes are committed to the staging branch.

2. Push to trigger Jenkins pipeline:
```bash
git push origin staging
```

3. Monitor Jenkins for build status.

4. After deployment, verify at:
- https://staging.portofolio.luthfie.my.id

## Manual Deployment (if needed)

1. SSH into staging server.

2. Pull latest changes:
```bash
cd /path/to/portofolio-web
git pull origin staging
```

3. Restart services:
```bash
docker compose -f docker-compose.staging.yml up -d --build
```
