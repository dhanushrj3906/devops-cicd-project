pipeline {
    agent any
    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }
        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv venv
                    venv/bin/pip install -r requirements.txt
                '''
            }
        }
        stage('Build') {
            steps {
                echo 'Application build completed'
            }
        }
        stage('Test') {
            steps {
                sh 'venv/bin/python -m pytest -v'
                echo 'Automated tests completed'
            }
        }
        stage('Docker Build') {
            steps {
                sh 'docker build -t flask-devops-app:3.0 .'
            }
        }
        stage('Docker Deploy') {
            steps {
                sh '''
                    docker rm -f flask-app-v2 || true
                    docker run -d -p 5001:5000 --restart unless-stopped --name flask-app-v2 flask-devops-app:3.0
                '''
            }
        }
    }
}

