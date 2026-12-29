# Dockerized Python Application

## Project Description
This is my first DevOps project.
I created a simple Python web application using Flask
and ran it inside a Docker container.

## Technologies Used
- Python
- Flask
- Docker

## Project Features
- Simple web application
- Docker containerization
- Environment variable support

## Build Docker Image
docker build -t ritika-devops-app .

## Run Docker Container
docker run -p 5000:5000 -e APP_MESSAGE="Hello Ritika" ritika-devops-app

## Application URL
http://localhost:5000


## CI Pipeline
This project uses GitHub Actions for Continuous Integration.

### Pipeline Stages
1. Install Python dependencies.
2. Check code quality using Flake8.
3. Run automated tests using Pytest.

### Trigger
The pipeline runs automatically on every push and pull request.

### Testing Tools
- Flake8
- Pytest
- GitHub Actions