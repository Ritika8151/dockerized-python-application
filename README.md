# Dockerized Python Application

## Project Description

This project demonstrates containerization and CI/CD automation using Python, Flask, Docker, and GitHub Actions.

The application is packaged inside a Docker container and automated workflows are used for testing, building, publishing, deployment validation, and rollback.

## Technologies Used

- Python
- Flask
- Docker
- GitHub Actions
- GitHub Container Registry (GHCR)
- Flake8
- Pytest

## Project Features

- Simple Python Flask web application
- Docker containerization
- Environment variable support
- Automated code linting
- Automated testing
- Docker image publishing to GHCR
- Deployment health check
- Automatic rollback demonstration

## Build Docker Image

```bash
docker build -t ritika-devops-app .
```

## Run Docker Container

```bash
docker run -p 5000:5000 -e APP_MESSAGE="Hello Ritika" ritika-devops-app
```

## Application URL

http://localhost:5000

## CI Pipeline

This project uses GitHub Actions for Continuous Integration.

### Pipeline Stages

1. Checkout source code.
2. Set up Python.
3. Install dependencies.
4. Check code quality using Flake8.
5. Run automated tests using Pytest.

### Trigger

The CI pipeline runs automatically on:
- Push to the main branch.
- Pull requests.
- Manual workflow dispatch.

## Automated Deployment and Rollback

The project uses GitHub Actions to automate Docker image building and publishing.

### Deployment Stages

1. Build the Docker image.
2. Publish the image to GitHub Container Registry.
3. Pull the newly published image.
4. Run the container on the GitHub Actions runner.
5. Perform an HTTP health check.

### Rollback Testing

The deployment health check was temporarily modified to simulate a deployment failure.

The rollback job was triggered automatically and successfully pulled and started the previously published Docker image.

After testing, the original health-check configuration was restored and the final workflow completed successfully.

### Docker Image

`ghcr.io/ritika8151/dockerized-python-application`

## Final Result

Successfully implemented a Dockerized Python application with automated CI/CD, Docker image publishing, deployment validation, and rollback testing using GitHub Actions.
