# AI DevOps Three-Tier Starter

Ready-made Task Manager used as the workload for AI + DevOps learning.

## Architecture
- Presentation: HTML/CSS/JavaScript served by Nginx
- Application: Python FastAPI REST API
- Data: PostgreSQL

Browser -> Nginx -> FastAPI -> PostgreSQL

## Run
Requirements: Docker Desktop with Docker Compose.

```bash
docker compose up --build -d
docker compose ps
```

Open:
- App: http://localhost:8080
- API docs: http://localhost:8000/docs
- API health: http://localhost:8000/health

Try adding, completing and deleting tasks.

## Useful commands
```bash
docker compose logs -f
docker compose logs -f backend
docker compose down
docker compose down -v   # deletes local database data
```

The credentials in compose are for local learning only. Replace them with secrets before shared or production use.

## Learning path
1. Run and inspect all three tiers.
2. Push to GitHub.
3. Add GitHub Actions: test -> build -> Trivy scan -> publish.
4. Add Terraform and Ansible.
5. Deploy to Kubernetes with persistent storage for PostgreSQL.
6. Add Prometheus/Grafana.
7. Build a separate AI assistant to analyze logs, metrics, deployment status and Trivy reports using controlled read-only tools.
