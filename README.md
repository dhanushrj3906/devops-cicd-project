Automated CI/CD Pipeline and Application Deployment Using Jenkins and Docker

## 1. Project Overview
This project demonstrates the automation of application building, testing, and deployment using DevOps tools.
A Python Flask application is integrated with Git, GitHub, Jenkins, and Docker to implement a Continuous Integration and Continuous Deployment (CI/CD) pipeline.
Whenever changes are pushed to the GitHub repository, Jenkins retrieves the source code, installs dependencies, executes automated tests, builds a Docker image, and deploys the application inside a Docker container.

**Deployment Approach:** Docker-based application deployment was implemented as an alternative to AWS EC2 deployment, with approval from the company.

## 2. Project Objectives
- Automate application build and deployment.
- Implement Continuous Integration and Continuous Deployment.
- Perform automated application testing.
- Containerize the application using Docker.
- Monitor application logs and container performance.
- Improve deployment reliability and security.

## 3. Technologies Used
- Python
- Flask
- Git
- GitHub
- Ubuntu Linux (WSL2)
- Jenkins
- Docker (company-approved deployment alternative to AWS EC2)
- Pytest

## 4. Project Architecture
Git → GitHub → Jenkins → Automated Testing → Docker Image Build → Docker Container Deployment → Flask Application

## 5. CI/CD Pipeline Stages
1. Checkout
2. Install Dependencies
3. Build
4. Automated Testing
5. Docker Image Build
6. Docker Container Deployment

## 6. Deployment Details
- Deployment platform: Docker
- Approval: Company-approved alternative to AWS EC2
- Application: Python Flask
- Container port: 5000
- Application URL: http://localhost:5001

## 7. Security Implementation
- Created a dedicated non-root Docker user named `appuser`.
- Configured the Dockerfile using the `USER appuser` instruction.
- Verified non-root execution inside the running container.

## 8. Testing and Monitoring
- Automated testing using Pytest.
- Docker container status verification.
- Application log monitoring.
- Resource monitoring using Docker stats.
- Container failure inspection.

## 9. Project Outcome
Successfully implemented a Jenkins-based CI/CD pipeline integrated with GitHub and Docker.
The pipeline automates source code retrieval, testing, Docker image creation, and application deployment. The application was successfully deployed and accessed through the browser.

## 10. Future Enhancements
- AWS EC2 deployment.
- Docker Hub integration with Jenkins.
- Application health checks.
- Production-grade application server.
- Advanced monitoring and notifications.
