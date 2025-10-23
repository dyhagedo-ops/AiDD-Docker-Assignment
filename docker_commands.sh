#!/bin/bash

# Navigate to your project directory
cd "/Users/dylanhagedorn/Downloads/AiDD - Assignment 7"

# Build the Docker image
echo "Building Docker image..."
docker build -t personal-website:latest .

# Run the container
echo "Running Docker container..."
docker run --rm -p 5002:5002 --name personal-website personal-website:latest

# Note: The container will run in the foreground. 
# To run in background, use: docker run -d --rm -p 5002:5002 --name personal-website personal-website:latest
