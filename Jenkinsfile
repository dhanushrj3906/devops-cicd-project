pipeline {
    agent any
    stages {
        stage('Checkout') {
            steps {
                echo 'Source code checkout stage'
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
                sh 'venv/bin/python -m py_compile app/app.py'
                echo 'Python syntax check passed'
            }
        }
    }
}
