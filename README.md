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