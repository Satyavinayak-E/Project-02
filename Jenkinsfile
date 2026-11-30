pipeline {
    agent any

    stages {
        stage('Check Windows Environment') {
            steps {
                bat 'where python'
                bat 'python --version'
            }
        }
    }
}
