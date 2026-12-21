pipeline {
  agent any
  environment {
    IMAGE = "kirangudupu/task-manager"
    TAG = "${BUILD_NUMBER}"
    EC2_USER = "ubuntu"
    QA_HOST = "172.31.9.51"
    PROD_HOST = "172.31.14.233"
  }
  triggers { githubPush() }
  stages {
    stage("Checkout") { steps { checkout scm } }
    stage("Install") { steps { sh "python3 -m venv venv && . venv/bin/activate && pip install -r requirements.txt pytest flake8" } }
    stage("Test") { steps { sh ". venv/bin/activate && pytest -q" } }
    stage("Quality") { steps { sh ". venv/bin/activate && flake8 app.py --max-line-length=120 || true" } }
    stage("Docker Build") { steps { sh "docker build -t $IMAGE:$TAG -t $IMAGE:latest ." } }
    stage("Trivy Scan") { steps { sh "trivy image --severity HIGH,CRITICAL --exit-code 0 $IMAGE:$TAG || true" } }
    stage("Push Docker Hub") { steps { withCredentials([usernamePassword(credentialsId: "dockerhub", usernameVariable: "U", passwordVariable: "P")]) { sh 'echo $P | docker login -u $U --password-stdin && docker push $IMAGE:$TAG && docker push $IMAGE:latest' } } }
    stage("Deploy QA") { steps { sshagent(credentials: ["ec2-ssh"]) { sh "ssh -o StrictHostKeyChecking=no $EC2_USER@$QA_HOST 'bash -s' < scripts/deploy.sh $IMAGE:latest" } } }
    stage("Health QA") { steps { sh "sleep 5 && curl -f http://$QA_HOST:5000/health" } }
    stage("Deploy Prod") { steps { sshagent(credentials: ["ec2-ssh"]) { sh "ssh -o StrictHostKeyChecking=no $EC2_USER@$PROD_HOST 'bash -s' < scripts/deploy.sh $IMAGE:latest" } } }
    stage("Health Prod") { steps { sh "sleep 5 && curl -f http://$PROD_HOST:5000/health" } }
  }
  post {
    success { echo "Pipeline SUCCESS QA then Prod" }
    failure { echo "Pipeline FAILED" }
  }
}
