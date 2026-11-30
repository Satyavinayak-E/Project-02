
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
                powershell '''
                    if (!(Test-Path "dist")) {
                        New-Item -ItemType Directory -Path "dist" | Out-Null
                    }

                    Compress-Archive -Path "app" `
                        -DestinationPath "dist/application.zip" `
                        -Force

                    Write-Host "Application packaged successfully"
                '''

                archiveArtifacts(
                    artifacts: 'dist/application.zip',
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
