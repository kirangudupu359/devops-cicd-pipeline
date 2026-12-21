pipeline{
 agent any
 environment{ IMAGE="kirangudupu359/task-manager"; TAG="${BUILD_NUMBER}" }
 stages{
  stage("Checkout"){steps{checkout scm}}
  stage("Install"){steps{sh "python3 -m venv venv && . venv/bin/activate && pip install -r requirements.txt"}}
  stage("Test"){steps{sh ". venv/bin/activate && pytest -q"}}
  stage("Quality"){steps{sh ". venv/bin/activate && flake8 app.py --max-line-length=120 || true"}}
  stage("Docker Build"){steps{sh "docker build -t $IMAGE:$TAG -t $IMAGE:latest ."}}
  stage("Trivy Scan"){steps{sh "trivy image --severity HIGH,CRITICAL --exit-code 0 $IMAGE:$TAG"}}
  stage("Push Docker Hub"){steps{withCredentials([usernamePassword(credentialsId:"dockerhub",usernameVariable:"U",passwordVariable:"P")]){sh 'echo $P | docker login -u $U --password-stdin && docker push $IMAGE:$TAG && docker push $IMAGE:latest'}}}
  stage("Deploy EC2"){steps{sshagent(credentials:["ec2-ssh"]){sh 'ssh -o StrictHostKeyChecking=no $EC2_USER@$EC2_HOST "bash -s" < scripts/deploy.sh $IMAGE:$TAG'}}}
  stage("Health Check"){steps{sh "curl -f http://$EC2_HOST:5000/health"}}
 }
 post{
  success{echo "Pipeline SUCCESS - notify team (email/Slack plugin)"}
  failure{echo "Pipeline FAILED - rollback script runs on deploy failure; notify team"}
 }
}
