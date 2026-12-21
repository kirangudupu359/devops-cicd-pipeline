# End-to-End Automated CI/CD Pipeline Using Jenkins, Docker, GitHub and AWS

## Problem
Manual deployment is slow and error-prone: test by hand, copy files to server, hope it works. This project automates everything: push code → tests → Docker image → security scan → deploy → health check → rollback if broken.

## Objectives
Flask task app (add/delete/complete/view pending), pytest, Docker, Jenkins, Trivy, Docker Hub, AWS EC2, no hardcoded secrets, persistent SQLite volume, low AWS cost.

## Architecture
```
Developer -> GitHub push -> Webhook -> Jenkins
Jenkins: checkout -> install -> pytest -> flake8 -> docker build -> Trivy scan
      -> push Docker Hub (versioned :BUILD_NUMBER + :latest)
      -> SSH deploy to AWS EC2 -> docker run -v taskdata:/app/data
      -> curl /health -> fail? rollback to previous image
User -> http://EC2-IP:5000
```

## Folder
app.py, templates/, static/, tests/test_app.py, Dockerfile, docker-compose.yml, Jenkinsfile, scripts/{deploy,rollback,health}.sh, requirements.txt, .gitignore

## Why each tool
Git/GitHub: code history + trigger. Jenkins: automation server. Docker: same app everywhere. Docker Hub: image store. Trivy: vulnerability scan. Pytest: automatic tests. EC2: cloud server. SQLite+volume: data survives container restart.

## Local on Windows WSL2 (exact commands)
```bash
wsl --install   # in PowerShell as Admin, restart, open Ubuntu
sudo apt update && sudo apt install -y python3 python3-pip python3-venv git docker.io
git clone https://github.com/kirangudupu359/devops-cicd-pipeline.git
cd devops-cicd-pipeline
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
pytest -q
python app.py   # open http://localhost:5000
# Docker local:
docker build -t task-manager .
docker run -p 5000:5000 -v taskdata:/app/data task-manager
# or: docker compose up --build
```

## Jenkins config
Install Jenkins + Docker + Trivy on EC2/local. Plugins: Git, Pipeline, SSH Agent, Credentials Binding. Create Pipeline job → Pipeline script from SCM → Git repo URL → Jenkinsfile. Credentials (Manage Jenkins → Credentials, never hardcode): `dockerhub` username/password (Docker Hub access token), `ec2-ssh` SSH private key. Env vars in job: EC2_HOST, EC2_USER=ubuntu.

## GitHub webhook
Repo Settings → Webhooks → Add: Payload URL `http://JENKINS-IP:8080/github-webhook/`, Content type application/json, Just push event. Jenkins job: check "GitHub hook trigger".

## Docker Hub
Create account + repository `kirangudupu359/task-manager`, create Access Token, store as Jenkins credential `dockerhub`.

## AWS EC2 (low cost)
t2.micro/t3.micro free-tier eligible, Ubuntu, security group allow 22 (your IP only), 5000, 8080 (Jenkins, your IP). Install docker: `sudo apt install -y docker.io && sudo usermod -aG docker ubuntu`. Stop instance when not demoing to save cost. No AWS keys in code — SSH key credential only.

## Testing / Troubleshooting
`pytest -q`; health: `curl localhost:5000/health`. Port busy: change -p 5001:5000. Permission docker: re-login after usermod. Webhook not firing: Jenkins must be public reachable, check GitHub webhook deliveries. Trivy missing: install from aquasecurity docs. Rollback: scripts/rollback.sh uses previous image saved by deploy.sh.

## Demo in interview
Show GitHub push → Jenkins stages green → Docker Hub new tag → app live on EC2 → add task → break a test / push change → show rollback/health. Explain each stage in simple words.

## Resume description
Built end-to-end CI/CD pipeline (Jenkins, Docker, GitHub webhooks, Trivy, Docker Hub, AWS EC2) deploying a Flask/SQLite task app with pytest, versioned images, health checks and automatic rollback; secrets via Jenkins credentials, persistent Docker volume.

## Interview Q&A (simple)
1. CI vs CD? CI = test/build on every push. CD = deploy automatically.
2. Why Docker? Same environment everywhere, no "works on my laptop".
3. Webhook? GitHub tells Jenkins "new code" instantly.
4. Image vs container? Image = recipe/package, container = running app.
5. Volume? Keeps database after container delete.
6. Rollback? Deploy previous stable image if health fails.
7. Secrets? Jenkins credentials/env, never in Git.
8. Trivy? Scans image for known vulnerabilities.
9. Jenkinsfile? Pipeline as code, stages in Git.
10. Health check? /health endpoint proves app is alive.
11. Versioned tag? BUILD_NUMBER tag lets rollback to exact version.
12. EC2 security group? Firewall rules for ports.
