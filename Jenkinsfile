pipeline {
    agent any

    environment {
        DOCKER_IMAGE = 'biotr/solar-forecast-backend'
        IMAGE_TAG = "${env.BUILD_NUMBER}"
        CONTAINER_NAME = 'solar-forecast-backend'
    }
    stages {
        stage('Checkout') {
            steps {
                git branch: 'master', url: 'https://github.com/Biotr/solar-forecast-backend'
                sh 'ls -la'
            }
        }
        stage('Build and Push Docker Image'){
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-creds',
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_PASS'
                    )]) {
                        sh '''
                            docker build -t "$DOCKER_IMAGE:$IMAGE_TAG" -t "$DOCKER_IMAGE:latest" ./app
                            echo "$DOCKER_PASS" | docker login -u "$DOCKER_USER" --password-stdin
                            docker push "$DOCKER_IMAGE:$IMAGE_TAG"
                            docker push "$DOCKER_IMAGE:latest"
                            docker logout
                        '''
                    }
            }
        }
        stage("Deploy"){
            steps{
                withCredentials([sshUserPrivateKey(
                        credentialsId: 'ec2-ssh-key',
                        keyFileVariable: 'SSH_KEY',
                        usernameVariable: 'SSH_USER'
                    )]){
                        sh '''
                            ssh -i "$SSH_KEY" -o StrictHostKeyChecking=no "$SSH_USER@$EC2_PUBLIC_IP" "
                            set -e
                            docker pull ${DOCKER_IMAGE}:${IMAGE_TAG}
                            docker rm -f ${CONTAINER_NAME} || true
                            docker run -d \
                                --name ${CONTAINER_NAME} \
                                --restart unless-stopped \
                                -p 8000:8000 \
                                ${DOCKER_IMAGE}:${IMAGE_TAG}
                            docker image prune -f
                        "
                        '''
                }
            }
        }
    }
}