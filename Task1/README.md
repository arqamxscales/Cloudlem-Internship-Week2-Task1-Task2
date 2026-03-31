# Task 1 - Containerize a Flask App

This task satisfies the Week 2 hands-on requirement to containerize a real app.

## Build image

```bash
docker build -t my-docker-app:1.0 .
```

## Run container

```bash
docker run --name my-docker-app -p 5000:5000 my-docker-app:1.0
```

Open: http://localhost:5000

## Push to Docker Hub

Replace `YOUR_DOCKERHUB_USERNAME`:

```bash
docker tag my-docker-app:1.0 YOUR_DOCKERHUB_USERNAME/my-docker-app:1.0
docker push YOUR_DOCKERHUB_USERNAME/my-docker-app:1.0
docker pull YOUR_DOCKERHUB_USERNAME/my-docker-app:1.0
```

## Screenshots to capture for submission

1. App running in browser (`Hello from Docker!`)
2. Dockerfile
3. Image build logs
4. Running container with port mapping
5. Docker Hub pushed image page
