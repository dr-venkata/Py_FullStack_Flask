# Command cheat sheet

## Local
`python -m venv .venv` | `pip install -r requirements.txt` | `python app.py` | `pytest -v`

## Git
`git status` | `git add .` | `git commit -m "Update portal"` | `git push`

## Docker
`docker build -t student-portal:1.0 .`
`docker run -d --name student-portal -p 5000:5000 student-portal:1.0`
`docker ps` | `docker ps -a` | `docker logs student-portal`
`docker stop student-portal` | `docker rm student-portal` | `docker images`

## EC2
`sudo apt-get update`
`sudo apt-get install -y docker.io`
`sudo systemctl enable --now docker`
`sudo docker build -t student-portal:1.0 .`
`sudo docker run -d --name student-portal -p 5000:5000 student-portal:1.0`
`sudo docker ps` | `sudo docker logs student-portal`

## Health
`curl http://localhost:5000/health`
