pipeline {
    agent any
    stages {
        stage("Build") {
            steps {
                sh "docker build -t my-app:${BUILD_NUMBER} ."
            }
        }
        stage("Test") {
            steps {
                sh "docker run --rm my-app:${BUILD_NUMBER} python -m unittest test_app.py"
            }
        }
        stage("Deploy") {
            steps {
                sh "docker rm -f my-app-container || true"
                sh "docker run -d --name my-app-container -p 5000:5000 my-app:${BUILD_NUMBER}"
            }
        }
    }
}
