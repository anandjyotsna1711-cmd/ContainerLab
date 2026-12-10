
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
