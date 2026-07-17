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

       // stage('Install Dependencies') {
         //   steps {
           //     sh 'pip3 install --break-system-packages -r requirements.txt'
           // }
        //}

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t booking-alert:${BUILD_NUMBER} .'
            }
        }

        stage('Run Docker Container') {
            steps {
                sh '''
                docker rm -f booking-alert || true
                docker run -d \
                --name booking-alert \
                --env-file .env \
                booking-alert:${BUILD_NUMBER}
                '''
            }
        }

        stage('Health Check') {
            steps {
                sh '''
                sleep 10

                echo "===== Running Containers ====="
                docker ps

                echo ""

                echo "===== Booking Alert Logs ====="
                docker logs booking-alert || true
                '''
            }
     }

        stage('Build Info') {
            steps {
               echo "Current Build Number: ${BUILD_NUMBER}"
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
