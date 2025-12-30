pipeline {
    agent any

    environment {
        // Name of the virtual environment folder
        VENV_NAME = "venv"
    }

    stages {
        stage('Clone Repository') {
            steps {
                // FIXED: We explicitly tell Jenkins which URL to clone.
                // This prevents the build from finishing instantly with nothing done.
                git 'https://github.com/justhassann/jenkins-flask-demo.git'
                echo 'Repository Cloned Successfully.'
            }
        }

        stage('Install Dependencies') {
            steps {
                echo 'Installing dependencies...'
                // WINDOWS FIX: 
                // 1. Used 'bat' instead of 'sh'
                // 2. Used 'python' instead of 'python3'
                // 3. Used backslashes (\\) and 'Scripts\activate.bat'
                bat """
                python -m venv %VENV_NAME%
                call %VENV_NAME%\\Scripts\\activate.bat
                pip install --upgrade pip
                pip install -r requirements.txt
                """
            }
        }

        stage('Run Unit Tests') {
            steps {
                echo 'Running Unit Tests...'
                // WINDOWS FIX: Activate venv using 'call' and run pytest
                bat """
                call %VENV_NAME%\\Scripts\\activate.bat
                pytest
                """
            }
        }

        stage('Build Application') {
            steps {
                echo 'Building Application...'
                // WINDOWS FIX: Use PowerShell to zip the files (replaces Linux 'tar')
                powershell "Compress-Archive -Path app.py, requirements.txt -DestinationPath app-package.zip -Force"
            }
        }

        stage('Deploy Application') {
            steps {
                echo 'Deploying Application...'
                // WINDOWS FIX: 
                // 1. Deploy to C:\Temp instead of /tmp (which doesn't exist on Windows)
                // 2. Use 'copy' instead of 'cp'
                bat """
                if not exist "C:\\Temp\\deployed_flask_app" mkdir "C:\\Temp\\deployed_flask_app"
                copy /Y app-package.zip "C:\\Temp\\deployed_flask_app\\"
                """
                echo 'Deployment complete: Files copied to C:\\Temp\\deployed_flask_app'
            }
        }
    }
}
