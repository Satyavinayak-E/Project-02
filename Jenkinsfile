
pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
    }

    environment {
        PYTHON = 'C:\\Users\\USER\\AppData\\Local\\Python\\bin\\python.exe'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
                echo 'GitHub source code checked out'
            }
        }

        stage('Validate') {
            steps {
                bat '"%PYTHON%" --version'
                bat '"%PYTHON%" -m py_compile app/app.py'
                echo 'Python syntax validation passed'
            }
        }

        stage('Test') {
            steps {
                bat '"%PYTHON%" -m unittest discover -s tests -v'
            }
        }

        stage('Package') {
            steps {
                bat 'if not exist dist mkdir dist'
                bat 'tar -czf dist/application.tar.gz app/'
                archiveArtifacts(
                    artifacts: 'dist/application.tar.gz',
                    fingerprint: true
                )
            }
        }
    }

    post {
        success {
            echo 'CI pipeline succeeded!'
        }
        failure {
            echo 'CI pipeline failed. Check Console Output.'
        }
        always {
            echo 'Pipeline finished.'
        }
    }
}

