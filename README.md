# Contoso Orders — AZ-400 Day 2

A small Python HTTP service for demonstrating CI, agents, concurrency, YAML templates, test reporting, artifacts, GitHub Actions and container builds. This is a classroom example, not a production HTTP server.

## 1. Local validation (macOS/Linux)

Requires Python 3.11+ and Git. Docker is optional for the container demo.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m pytest -v
python app.py
```

Windows PowerShell activation: `.venv\Scripts\Activate.ps1`.
In another terminal:

```bash
curl http://localhost:8080/
curl http://localhost:8080/health
```

Expected: `{"service": "Contoso Orders", "total": 300}` and `{"status": "healthy"}`. Unknown paths return HTTP 404. Stop the server with Ctrl+C.

## 2. Tests and coverage

```bash
mkdir -p results
python -m pytest -v --junitxml=results/junit.xml --cov=app --cov-report=term-missing --cov-report=xml:results/coverage.xml
```

Five tests should pass. Baseline line coverage is approximately 41% because these tests cover the calculation function, not the HTTP handler. Use this to explain coverage versus test pass rate. No minimum coverage gate is imposed. Dependency ranges are intentional for teaching; lock reviewed versions for enterprise use.

## 3. Push to an empty repository

Create an empty repository named `az400-day2-contoso-orders` in Azure Repos or GitHub. From this folder:

```bash
git init -b main
git add .
git commit -m "Initialize Contoso Orders CI demo"
git remote add origin YOUR_REPOSITORY_URL
git push -u origin main
```

Replace YOUR_REPOSITORY_URL with your own repository URL. For a second remote, use `git remote add github YOUR_GITHUB_REPOSITORY_URL` and `git push -u github main`. Do not commit credentials.

## 4. Azure Pipelines

In Azure DevOps, Pipelines > New pipeline > select your repository > Existing Azure Pipelines YAML file > `/azure-pipelines.yml` > Run. This pipeline uses a Microsoft-hosted Ubuntu agent, the reusable test template, test and coverage publishing, then a dependent packaging job that publishes `contoso-orders`. Review Tests, Code Coverage and artifacts. For Azure Repos PR validation configure a build validation branch policy; YAML PR triggers are not supported for Azure Repos Git. 

For the agent pool demo, register a supported self-hosted agent and change `pool` to `name: YOUR_POOL_NAME` (remove `vmImage`). Ensure Bash, Python and required agent task capabilities are available. UsePythonVersion on self-hosted agents requires an appropriately populated agent tool cache; alternatively remove the task and use an installed Python version.

## 5. Parallel jobs

Create a second pipeline using `/parallel-demo.yml` and run manually. It runs Python 3.11 and 3.12 matrix jobs followed by Summary. The short sleep makes concurrency visible. Two available parallel slots are needed to see simultaneous execution; otherwise jobs queue. Hosted parallelism may require organizational approval or capacity.

## 6. GitHub Actions

Push to GitHub, then open Actions > Contoso Orders CI. The workflow runs on pushes to main, PRs targeting main, and manual dispatch. It publishes JUnit and coverage files as an artifact and builds and smoke-tests the Docker image in a dependent job. No cloud secrets are needed.

## 7. Docker

Stop the local Python server first if port 8080 is occupied.

```bash
docker build -t contoso-orders:local .
docker run --rm -p 127.0.0.1:8080:8080 contoso-orders:local
```

In another terminal use the same curl commands. Stop with Ctrl+C. The image uses Python 3.12 slim, a non-root user and a health check. No runtime pip dependencies are required. Azure Container Registry push and App Service deployment are separate extensions requiring Azure resources and authentication; they are not configured here.

## 8. Demonstrate a failed build

On a feature branch, temporarily change the return expression in calculate_total to `price + quantity`, run the tests and observe the failure. Revert the change, rerun and show recovery. Push the branch and open a PR to demonstrate GitHub CI or Azure Repos build validation (after configuring the policy). Do not merge the broken change.

## Validation status

Locally checked with Python 3.13.5, pytest 9.0.2 and pytest-cov 7.0.0: five tests passed, 41% coverage; HTTP root, health and unknown-path checks passed on a temporary loopback port (port 8080 startup not verified); all four YAML files parsed. Docker was not available in the validation environment; hosted pipelines and container builds have not been executed. YAML parsing is not a hosted schema or execution validation. Run both CI systems in your own accounts before teaching.
