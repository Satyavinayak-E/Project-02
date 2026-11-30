
pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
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
                sh 'python3 --version'
                sh 'python3 -m py_compile app/app.py'
            }
        }

        stage('Test') {
            steps {
                sh 'python3 -m unittest discover -s tests -v'
            }
        }

        stage('Package') {
            steps {
                sh 'mkdir -p dist'
                sh 'tar -czf dist/application.tar.gz app/'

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

