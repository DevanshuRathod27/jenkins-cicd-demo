# Jenkins CI/CD Pipeline Demo

A simple CI/CD pipeline using **Jenkins** and **Docker** to automatically build, test, and deploy a Python web application on every commit.

## Project Structure
- `app.py` — Simple Python HTTP server running on port `5000`
- `test_app.py` — Unit test (`unittest`) verifying the app response
- `Dockerfile` — Containerizes the Python application
- `Jenkinsfile` — Declarative Jenkins pipeline with `Build`, `Test`, and `Deploy` stages

## Pipeline Stages
1. **Build:** Builds a Docker image tagged with the Jenkins build number (`my-app:${BUILD_NUMBER}`).
2. **Test:** Runs unit tests inside the built Docker container.
3. **Deploy:** Replaces any existing container and runs the new container on port `5000`.

## Trigger
Configured in Jenkins using **Poll SCM** (`* * * * *`) to automatically trigger the pipeline when new commits are pushed to `main`.
