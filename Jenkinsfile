pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Python Version') {
            steps {
                sh 'python3 --version'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh 'pip3 install --break-system-packages -r requirements.txt'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t booking-alert:latest .'
            }
        }

        stage('Run Docker Container') {
            steps {
                sh '''
                docker rm -f booking-alert || true
                docker run -d --name booking-alert booking-alert:latest
                '''
            }
        }
    }

    post {

        success {
            echo "Build Successful"
        }

        failure {
            echo "Build Failed"
        }

        always {
            echo "Pipeline Finished"
        }

    }
}
