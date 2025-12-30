pipeline {
    agent any

    environment {
        // Create a virtual environment directory
        VENV_NAME = "venv"
    }

    stages {
        stage('Clone Repository') {
            steps {
                // The 'checkout scm' command automatically pulls from the GitHub repo
                checkout scm
                echo 'Repository Cloned Successfully.'
            }
        }

        stage('Install Dependencies') {
            steps {
                echo 'Installing dependencies...'
                // Windows Fix: Use 'bat' instead of 'sh'
                // Windows Fix: Use 'python' instead of 'python3'
                // Windows Fix: Use backslashes (\\) for paths
                // We chain commands with '&&' to ensure the venv is active for the pip install
                bat """
                python -m venv ${VENV_NAME}
                call ${VENV_NAME}\\Scripts\\activate.bat
                pip install --upgrade pip
                pip install -r requirements.txt
                """
            }
        }

        stage('Run Unit Tests') {
            steps {
                echo 'Running Unit Tests...'
                // Windows Fix: Activate venv and run pytest
                bat """
                call ${VENV_NAME}\\Scripts\\activate.bat
                pytest
                """
            }
        }

        stage('Build Application') {
            steps {
                echo 'Building Application...'
                // Windows Fix: Use PowerShell to create a zip file (replacing Linux 'tar')
                // This creates 'app-package.zip' containing app.py and requirements.txt
                powershell "Compress-Archive -Path app.py, requirements.txt -DestinationPath app-package.zip -Force"
            }
        }

        stage('Deploy Application') {
            steps {
                echo 'Deploying Application...'
                // Windows Fix: Deploy to C:\Temp instead of /tmp
                // Windows Fix: Use 'copy' instead of 'cp'
                bat """
                if not exist "C:\\Temp\\deployed_flask_app" mkdir "C:\\Temp\\deployed_flask_app"
                copy app-package.zip "C:\\Temp\\deployed_flask_app\\"
                """
                echo 'Deployment complete: Files copied to C:\\Temp\\deployed_flask_app'
            }
        }
    }
}
