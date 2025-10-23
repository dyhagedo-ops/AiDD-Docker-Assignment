#!/bin/bash

echo "=== Docker Status Check ==="
echo "1. Checking if Docker is running..."
docker version

echo -e "\n2. Available Docker images:"
docker images

echo -e "\n3. Running containers:"
docker ps

echo -e "\n4. All containers (including stopped):"
docker ps -a

echo -e "\n=== Build and Run Instructions ==="
echo "To build: docker build -t personal-website:latest ."
echo "To run: docker run --rm -p 5002:5002 --name personal-website personal-website:latest"
echo "To run in background: docker run -d --rm -p 5002:5002 --name personal-website personal-website:latest"
echo "Website will be available at: http://localhost:5002"
echo "Add project page: http://localhost:5002/add_project"
