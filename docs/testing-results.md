PROJECT TESTING AND VALIDATION RESULTS

1. GitHub Repository Test
   Result: Successful
   Source code repository verified.

2. Jenkins Pipeline Test
   Result: Successful
   All configured pipeline stages completed.

3. Automated Testing
   Result: Successful
   Pytest execution completed successfully.

4. Docker Image Build Test
   Result: Successful
   Docker images built successfully.

5. Docker Deployment Test
   Result: Successful
   Flask application deployed inside Docker container.

6. Container Security Test
   Result: Successful
   Application executed using non-root user appuser.
   UID: 100
   GID: 101

7. Application Browser Test
   Result: Successful
   Application accessed at:
   http://localhost:5001

8. Monitoring Test
   Result: Successful
   Docker logs and resource usage checked.

9. Rollback Test
   Result: Successful
   Previous Docker image version deployed successfully.

FINAL RESULT
The Jenkins-based CI/CD pipeline was successfully
implemented and tested using GitHub and Docker.

Docker deployment was used as a company-approved
alternative to AWS EC2 deployment.
