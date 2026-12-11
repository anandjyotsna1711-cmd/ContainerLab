
# ContainerLab 🐳

A containerized Notes Management Application built using Flask, SQLite, Redis and Docker.

## Features

- Create and delete notes
- Persistent SQLite database storage
- Redis-powered visit counter
- Docker containerization
- Multi-container orchestration using Docker Compose
- Shared container networking

## Tech Stack

- Python
- Flask
- SQLite
- Redis
- Docker
- Docker Compose
- HTML and CSS

## Project Structure

ContainerLab/
├── app/
│   ├── app.py
│   └── templates/
│       └── index.html
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
└── README.md

## Run Locally Using Docker

Clone the repository:

    git clone YOUR_REPOSITORY_URL

Navigate into the project:

    cd ContainerLab

Build and start containers:

    docker compose up --build -d

Open the application:

    http://localhost:5000

View running containers:

    docker compose ps

View logs:

    docker compose logs

Stop containers:

    docker compose down

## Docker Volumes

The application uses named Docker volumes to preserve data.

- notes_data: Stores SQLite notes.
- redis_data: Reserved for Redis persistence.

## Author

Built as part of Week 3 - Docker Containerization.

## Continuous Integration and Deployment

ContainerLab uses GitHub Actions to automate its CI/CD pipeline.

### Workflow

The workflow runs automatically on pushes and pull requests to the main branch.

It performs the following steps:

1. Checks out the repository.
2. Sets up Python 3.12 and installs dependencies.
3. Runs automated application tests.
4. Validates the Docker Compose configuration.
5. Builds the Docker image.
6. Starts containers and performs an HTTP smoke test.
7. Optionally publishes the Docker image to Docker Hub.

### Repository Secrets

Docker Hub publishing uses GitHub Actions repository secrets:

- DOCKERHUB_USERNAME
- DOCKERHUB_TOKEN

Credentials are never stored in the source code.

### Workflow Location

.github/workflows/ci-cd.yml

