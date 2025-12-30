pipeline {
    agent any

    environment {
        // Create a virtual environment directory to keep things clean
        VENV_NAME = "venv"
    }

    stages {
        stage('Clone Repository') {
            steps {
                // The 'checkout scm' command automatically pulls from the GitHub repo 
                // configured in the Jenkins job setup.
                checkout scm
                echo 'Repository Cloned Successfully.'
            }
        }

        stage('Install Dependencies') {
            steps {
                echo 'Installing dependencies...'
                // Create virtual env and install requirements
                sh """
                python3 -m venv ${VENV_NAME}
                . ${VENV_NAME}/bin/activate
                pip install --upgrade pip
                pip install -r requirements.txt
                """
            }
        }

        stage('Run Unit Tests') {
            steps {
                echo 'Running Unit Tests...'
                // Activate venv and run pytest
                sh """
                . ${VENV_NAME}/bin/activate
                pytest
                """
            }
        }

        stage('Build Application') {
            steps {
                echo 'Building Application...'
                // Simulation: Creating a zip archive of the app for "distribution"
                sh 'tar -czf app-package.tar.gz app.py requirements.txt'
            }
        }

        stage('Deploy Application') {
            steps {
                echo 'Deploying Application...'
                // Simulation: Copying the artifact to a /tmp directory
                sh 'mkdir -p /tmp/deployed_flask_app'
                sh 'cp app-package.tar.gz /tmp/deployed_flask_app/'
                echo 'Deployment complete: Files copied to /tmp/deployed_flask_app'
            }
        }
    }
}