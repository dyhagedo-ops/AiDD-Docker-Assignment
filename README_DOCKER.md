This project has been dockerized. Follow the steps below to build, run, test, and capture the required screenshots.

Local Docker (macOS, zsh):

1. Build the Docker image:

   docker build -t personal-website:latest .

2. Run the container:

   docker run --rm -p 5002:5002 --name personal-website personal-website:latest

3. In Docker Desktop take screenshots of:
   - Images tab showing `personal-website:latest`
   - Containers tab showing `personal-website` running

4. Open the website in your browser and take a screenshot of the site running from the container:
   http://localhost:5002/add_project

Useful Docker commands for screenshots (Terminal):

- List images:
  docker images

- List running containers:
  docker ps

- Show container logs:
  docker logs personal-website

Using docker-compose (optional):

- Start:
  docker-compose up --build

- Stop:
  docker-compose down

GitHub Codespaces / Actions:

1. Push the repository to GitHub and open it in Codespaces.
2. In Codespaces open the forwarded port for 5002 (Codespaces will show a preview URL). Take a screenshot of the website running in Codespaces.
3. GitHub Actions:
   - The included workflow `.github/workflows/ci.yml` runs tests with pytest and builds the Docker image. After pushing, open the Actions tab and take a screenshot of the workflow run.

Testing locally:

1. Install test dependencies (if not installed):
   python -m pip install pytest

2. Run tests:
   pytest -q

Files added for Dockerization and testing:
- `Dockerfile`
- `.dockerignore`
- `docker-compose.yml`
- `.github/workflows/ci.yml`
- `tests/test_app.py`
- `tests/test_dal.py`

When done, add/commit/push these files to your GitHub repo and follow the Codespaces and Actions instructions above to capture the three required screenshots.
