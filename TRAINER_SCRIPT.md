# 60-minute trainer script

### 0–5 min: Architecture
“Follow one code change from source to a running container.” Draw Developer → GitHub → Actions (test/build) → Docker → EC2 → Browser.

### 5–15 min: Flask application
Open `app.py`. Explain Flask, routes, GET/POST, form validation, SQLite, redirects and `/health`. Open `templates/index.html` to explain the UI and templating. Demonstrate adding and deleting a student and opening `/health`.

### 15–25 min: Git
Show `git status`, `git add`, `git commit`, `git log --oneline`, push. Explain working tree, staging, commit history and collaboration. Make a visible text change.

### 25–35 min: Docker
Explain Dockerfile, image vs container, build context, COPY, ports and layers. Run build and container commands. Show `docker ps`, logs, browser and health endpoint. Explain `0.0.0.0` and host/container port mapping.

### 35–45 min: CI
Open `.github/workflows/ci.yml`. Explain triggers, runner, steps, actions, dependency installation, pytest and Docker build. Push and review Actions results. Emphasize CI validates, it is not necessarily CD.

### 45–55 min: Cloud and troubleshooting
Explain EC2, SSH, Docker, security groups, IP and port. Demonstrate deployment/verification if instance prepared. Exercises: container exit (logs), port conflict (mapping), unreachable app (bind/security group), CI failure (inspect/reproduce). Explain rollback using previous known-good image tag.

### 55–60 min: Q&A
Summarize commit → test → build → deploy → verify. Discuss production considerations: WSGI, TLS, persistent DB, monitoring, secrets, backup and rollback.

### Live-change/failure exercise
Make a UI heading change, commit and push. Temporarily break a test assertion to show red CI, restore it and push to green.

### Safety
Use dummy data; never display credentials. Restrict SSH and demo ingress to your IP. Avoid exposing the development server in production.
