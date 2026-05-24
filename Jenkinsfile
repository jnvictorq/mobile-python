
---

## 📄 Jenkinsfile

```groovy
pipeline {
    agent any

    environment {
        SAUCE_USERNAME = credentials('sauce-username')
        SAUCE_ACCESS_KEY = credentials('sauce-access-key')
        PYTHON_ENV = "${WORKSPACE}/venv"
    }

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/jnvictorq/mobile-python.git'
            }
        }

        stage('Setup Python') {
            steps {
                sh '''
                    python -m venv ${PYTHON_ENV}
                    . ${PYTHON_ENV}/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Run Tests') {
            steps {
                sh '''
                    . ${PYTHON_ENV}/bin/activate
                    pytest -v --html=evidence/report.html --self-contained-html
                '''
            }
        }

        stage('Archive Evidence') {
            steps {
                archiveArtifacts artifacts: 'evidence/**', fingerprint: true
                junit 'evidence/*.xml'
            }
        }
    }

    post {
        always {
            echo 'Pipeline finalizado. Evidencias archivadas.'
        }
        success {
            echo '✅ Todas las pruebas pasaron correctamente.'
        }
        failure {
            echo '❌ Algunas pruebas fallaron. Revisar evidencias.'
        }
    }
}
