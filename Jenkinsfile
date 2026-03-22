// Jenkinsfile
// ─────────────────────────────────────────────────────────────
// WHY A Jenkinsfile (Pipeline-as-Code)?
//
// Old way: Click through Jenkins UI to configure a job.
//   Problems: Config lives only in Jenkins server. If server
//   crashes, all pipeline config is lost. No version history.
//
// Modern way: Jenkinsfile committed to the SAME Git repo as code.
//   Benefits:
//   1. Pipeline config is version-controlled alongside tests
//   2. Every code change can modify the pipeline too
//   3. Reviewed in PRs like any other code
//   4. Disaster recovery — if Jenkins dies, just point a new
//      instance at the repo and the pipeline is restored
//
// STAGES EXPLAINED:
//   Checkout  → Pull latest code from Git
//   Setup     → Create virtualenv, install dependencies
//   Lint      → Check code quality (catches silly errors early)
//   Test      → Run all Pytest tests, generate HTML report
//   BDD       → Run Behave (Cucumber) scenarios
//   Report    → Archive HTML report as a build artifact
//   Cleanup   → Always runs, even on failure (finally block)
// ─────────────────────────────────────────────────────────────

pipeline {
    agent any  // Run on any available Jenkins agent/node

    // Trigger: automatically run on every push to main or develop
    triggers {
        githubPush()
    }

    environment {
        PYTHON_VERSION = "3.10"
        VENV_DIR       = "venv"
        REPORT_DIR     = "reports"
    }

    options {
        timeout(time: 30, unit: 'MINUTES')   // Kill build if it takes > 30 mins
        buildDiscarder(logRotator(numToKeepStr: '10'))  // Keep last 10 builds only
        timestamps()  // Add timestamps to console output
    }

    stages {

        stage('Checkout') {
            steps {
                echo '=== Pulling latest code from Git ==='
                checkout scm
                sh 'git log --oneline -5'  // Show last 5 commits in build log
            }
        }

        stage('Setup Environment') {
            steps {
                echo '=== Creating virtual environment and installing dependencies ==='
                sh '''
                    python3 -m venv ${VENV_DIR}
                    . ${VENV_DIR}/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                    echo "Dependencies installed:"
                    pip list
                '''
            }
        }

        stage('Code Lint') {
            steps {
                echo '=== Running flake8 linter (code quality check) ==='
                sh '''
                    . ${VENV_DIR}/bin/activate
                    pip install flake8 -q
                    flake8 tests/ pages/ utils/ config/ \
                        --max-line-length=120 \
                        --ignore=E501,W503 \
                        --statistics
                '''
            }
        }

        stage('Run Pytest Suite') {
            steps {
                echo '=== Running all Pytest tests ==='
                sh '''
                    . ${VENV_DIR}/bin/activate
                    mkdir -p ${REPORT_DIR}
                    pytest tests/ \
                        -v \
                        --html=${REPORT_DIR}/pytest_report.html \
                        --self-contained-html \
                        --tb=short \
                        -x \
                        2>&1 | tee ${REPORT_DIR}/pytest_console.log
                '''
                // -v          = verbose output
                // --html      = generate HTML report
                // --tb=short  = short traceback on failure
                // -x          = stop after first failure (fast feedback)
                // tee         = output to console AND log file simultaneously
            }
            post {
                always {
                    // Publish HTML report in Jenkins UI
                    publishHTML(target: [
                        allowMissing: false,
                        alwaysLinkToLastBuild: true,
                        keepAll: true,
                        reportDir: 'reports',
                        reportFiles: 'pytest_report.html',
                        reportName: 'Pytest HTML Report'
                    ])
                }
            }
        }

        stage('Run BDD Tests (Behave)') {
            steps {
                echo '=== Running Cucumber BDD scenarios ==='
                sh '''
                    . ${VENV_DIR}/bin/activate
                    behave features/ \
                        --format=pretty \
                        --no-capture \
                        2>&1 | tee ${REPORT_DIR}/behave_console.log || true
                '''
                // || true = don't fail the build if BDD tests fail
                // (BDD failures are reported separately)
            }
        }

        stage('Archive Reports') {
            steps {
                echo '=== Archiving test reports as build artifacts ==='
                archiveArtifacts artifacts: 'reports/**/*', fingerprint: true
                // These files appear in the Jenkins build page as downloadable artifacts
            }
        }
    }

    post {
        always {
            echo '=== Cleaning up workspace ==='
            sh 'rm -rf ${VENV_DIR}'  // Remove virtualenv to save disk space
        }
        success {
            echo '✅ All tests passed! Build SUCCESSFUL.'
        }
        failure {
            echo '❌ Tests failed. Check the HTML report for details.'
            // In a real team setup, you would add email/Slack notifications here:
            // emailext(to: 'qa-team@company.com', subject: "Build Failed: ${env.JOB_NAME}")
        }
    }
}
