// Cross-platform pipeline: runs on a Windows node (bat) or a Linux node (sh).
// run() picks the right shell, and VENV_PY points at the venv's Python,
// which lives in .venv\Scripts on Windows and .venv/bin on Linux.

def run(String command) {
    if (isUnix()) {
        sh command
    } else {
        bat command
    }
}

def venvPython() {
    return isUnix() ? '.venv/bin/python' : '.venv\\Scripts\\python.exe'
}

pipeline {
    agent any

    environment {
        APP_VERSION = '0.1.0'
        IMAGE_TAG = "allergen-checker:${APP_VERSION}-${BUILD_NUMBER}"
    }

    options {
        disableConcurrentBuilds()
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
                run 'git rev-parse --short HEAD'
            }
        }

        stage('Install dependencies') {
            steps {
                script {
                    if (isUnix()) {
                        sh 'python3 --version'
                        sh 'python3 -m venv .venv'
                    } else {
                        // Prefer the Windows "py" launcher; fall back to "python".
                        bat '''
                            where py >nul 2>nul
                            if %ERRORLEVEL% EQU 0 (
                                py -3 --version
                                py -3 -m venv .venv
                            ) else (
                                python --version
                                python -m venv .venv
                            )
                        '''
                    }
                }
                run "${venvPython()} -m pip install -r requirements.txt"
            }
        }

        stage('Source validation') {
            steps {
                run "${venvPython()} -m compileall -q src tests scripts"
            }
        }

        stage('Unit tests') {
            steps {
                run "${venvPython()} -m pytest -m \"not integration and not regression\" --junitxml=reports/unit.xml"
            }
            post {
                always {
                    junit testResults: 'reports/unit.xml', allowEmptyResults: true
                }
            }
        }

        stage('Integration tests') {
            steps {
                run "${venvPython()} -m pytest -m integration --junitxml=reports/integration.xml"
            }
            post {
                always {
                    junit testResults: 'reports/integration.xml', allowEmptyResults: true
                }
            }
        }

        stage('Regression tests') {
            steps {
                run "${venvPython()} -m pytest -m regression --junitxml=reports/regression.xml"
            }
            post {
                always {
                    junit testResults: 'reports/regression.xml', allowEmptyResults: true
                }
            }
        }

        stage('Package release') {
            steps {
                run "${venvPython()} scripts/package_release.py"
                archiveArtifacts artifacts: 'dist/*.zip', fingerprint: true
            }
        }

        stage('Build and run Docker image') {
            steps {
                run "docker build --tag ${env.IMAGE_TAG} ."
                run "docker run --rm ${env.IMAGE_TAG} peanut"
            }
        }
    }

    post {
        always {
            echo "Pipeline completed for ${env.IMAGE_TAG} (build ${env.BUILD_NUMBER})"
        }
    }
}
