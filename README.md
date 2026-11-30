# Flask Student Management Portal — Trainer Demo
Small Flask + SQLite application for teaching Git, Docker, GitHub Actions CI, deployment and troubleshooting.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate | macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Browse http://127.0.0.1:5000 and /health.

## Tests
```bash
pytest -v
```

## Docker
```bash
docker build -t student-portal:1.0 .
docker run -d --name student-portal -p 5000:5000 student-portal:1.0
docker ps
docker logs student-portal
curl http://localhost:5000/health
```
Stop/remove: `docker stop student-portal && docker rm student-portal`.

## Git
```bash
git init
git add .
git commit -m "Initial Flask portal"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/student-portal-demo.git
git push -u origin main
```
Workflow runs on push/PR to main, tests, and builds a Docker image.

## AWS EC2 sandbox deployment (Ubuntu)
1. SSH into your sandbox EC2, restricting SSH to your IP.
2. Install Docker:
```bash
sudo apt-get update
sudo apt-get install -y docker.io
sudo systemctl enable --now docker
```
3. Clone repository and build:
```bash
git clone https://github.com/YOUR_USERNAME/student-portal-demo.git
cd student-portal-demo
sudo docker build -t student-portal:1.0 .
```
4. Run:
```bash
sudo docker run -d --name student-portal -p 5000:5000 student-portal:1.0
sudo docker ps
sudo docker logs student-portal
```
Open `http://EC2_PUBLIC_IP:5000` if TCP 5000 is temporarily allowed from your IP. Check `/health`.

## Troubleshooting practice
- Build fails: inspect build output, requirements, COPY paths and build context.
- Container exits: `docker ps -a`, `docker logs`.
- Port conflict: use `-p 8080:5000` instead.
- Unreachable: inspect container, mapping, bind address (`0.0.0.0`), security group and URL.
- CI fails: inspect failing step, reproduce with pytest locally.
- Rollback: run previous known-good image tag; avoid relying on mutable `latest`.

## Production gaps
Demo Flask server only; production should use WSGI server/reverse proxy, TLS, persistent database, secrets management, monitoring, backups and a documented rollback process. SQLite in the container is not persistent through container replacement unless a volume is configured.
