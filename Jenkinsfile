pipeline {
    agent any

    environment {
        APP_VERSION = '0.1.0'
        IMAGE_TAG = "allergen-checker:${APP_VERSION}-${BUILD_NUMBER}"
    }

    options {
        timestamps()
        disableConcurrentBuilds()
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
                sh 'git rev-parse --short HEAD'
            }
        }

        stage('Install dependencies') {
            steps {
                sh 'python3 --version'
                sh 'python3 -m venv .venv'
                sh '.venv/bin/python -m pip install -r requirements.txt'
                sh 'mkdir -p reports'
            }
        }

        stage('Source validation') {
            steps {
                sh '.venv/bin/python -m compileall -q src tests scripts'
            }
        }

        stage('Unit tests') {
            steps {
                sh '.venv/bin/python -m pytest -m "not integration and not regression" --junitxml=reports/unit.xml'
            }
            post {
                always {
                    junit testResults: 'reports/unit.xml', allowEmptyResults: true
                }
            }
        }

        stage('Integration tests') {
            steps {
                sh '.venv/bin/python -m pytest -m integration --junitxml=reports/integration.xml'
            }
            post {
                always {
                    junit testResults: 'reports/integration.xml', allowEmptyResults: true
                }
            }
        }

        stage('Regression tests') {
            steps {
                sh '.venv/bin/python -m pytest -m regression --junitxml=reports/regression.xml'
            }
            post {
                always {
                    junit testResults: 'reports/regression.xml', allowEmptyResults: true
                }
            }
        }

        stage('Package release') {
            steps {
                sh '.venv/bin/python scripts/package_release.py'
                archiveArtifacts artifacts: 'dist/*.zip', fingerprint: true
            }
        }

        stage('Build and run Docker image') {
            steps {
                sh 'docker build --tag "$IMAGE_TAG" .'
                sh 'docker run --rm "$IMAGE_TAG" peanut'
            }
        }
    }

    post {
        always {
            echo "Pipeline completed for ${IMAGE_TAG} (build ${BUILD_NUMBER})"
        }
    }
}
