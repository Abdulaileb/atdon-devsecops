# Rebecca DevSecOps Learning Project - AI Coding Agent Instructions

## Project Overview
A comprehensive DevSecOps learning platform featuring a production-ready Task Management API. The project serves as a practical environment for mastering DevOps concepts from fundamentals to advanced practices through hands-on implementation without AI assistance.

## Project Structure
```
├── app.py                      # Main Flask application (Task Management API)
├── requirements.txt            # Python dependencies
├── Dockerfile                  # Multi-stage container build
├── docker-compose.yml          # Local development stack (app, db, redis, monitoring)
├── tests/                      # pytest test suite
│   └── test_api.py
├── k8s/                        # Kubernetes manifests
│   └── deployment.yaml         # Full K8s configuration (deployment, service, ingress, HPA)
├── .github/workflows/          # CI/CD pipelines
│   └── ci-cd.yml              # GitHub Actions pipeline
├── monitoring/                 # Observability configuration
│   └── prometheus.yml
├── DEVSECOPS-ROADMAP.md       # Complete learning curriculum (24 weeks)
└── HANDS-ON-EXERCISES.md      # 44 practice exercises with time targets
```

## Application Architecture

### Task Management API (Flask)
- **RESTful endpoints**: CRUD operations for tasks with filtering
- **Database**: PostgreSQL with SQLAlchemy ORM
- **Health checks**: `/health` (liveness) and `/ready` (readiness) for K8s
- **Logging**: Structured logging with rotating file handler
- **Error handling**: Comprehensive error handlers (404, 500)
- **Configuration**: Environment-based (DATABASE_URL, PORT)

**Key Design Patterns:**
- Database models with timestamps: `created_at`, `updated_at`
- Response format: `{'success': bool, 'data/error': ...}`
- Status field values: `pending`, `in_progress`, `completed`
- Priority levels: `low`, `medium`, `high`

### Infrastructure Components

**Docker Setup:**
- Multi-stage build for optimized image size (<200MB target)
- Non-root user (uid 1000) for security
- Health checks with curl
- Gunicorn WSGI server (4 workers, 120s timeout)

**Docker Compose Stack:**
- `app`: Task API on port 5000
- `db`: PostgreSQL 15 on port 5432
- `redis`: Redis 7 on port 6379 (for future caching)
- `prometheus`: Metrics collection on port 9090
- `grafana`: Dashboards on port 3000 (admin/admin)

**Kubernetes Architecture:**
- Namespace: `task-api`
- Deployment: 3 replicas with rolling update strategy
- HPA: Scale 3-10 pods based on CPU (70%) and memory (80%)
- StatefulSet: PostgreSQL with persistent storage (10Gi)
- Ingress: NGINX with TLS (cert-manager)
- NetworkPolicy: Restrict pod-to-pod communication

### CI/CD Pipeline (GitHub Actions)

**Pipeline Stages:**
1. **Lint** (parallel): Ruff, Black, isort
2. **Security** (parallel): Bandit, Safety
3. **Test**: pytest with PostgreSQL service, coverage reports
4. **Build**: Docker image with multi-stage build
5. **Container Scan**: Trivy vulnerability scanning
6. **Deploy Dev**: Auto-deploy to development environment
7. **Deploy Prod**: Manual approval for production

**Best Practices Implemented:**
- Dependency caching for faster builds
- Matrix builds for multiple Python versions
- Artifacts upload (coverage, security reports)
- SARIF format for GitHub Security integration

## Development Workflow

### Local Development
```bash
# 1. Start dependencies
docker-compose up -d db redis

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run application
python app.py

# 5. Run tests
pytest tests/ -v --cov

# 6. Run linters
ruff check .
black --check .
isort --check-only .
```

### Docker Workflow
```bash
# Build image
docker build -t task-api:latest .

# Run full stack
docker-compose up -d

# View logs
docker-compose logs -f app

# Run tests in container
docker-compose exec app pytest tests/

# Cleanup
docker-compose down -v
```

### Kubernetes Workflow
```bash
# Apply manifests
kubectl apply -f k8s/

# Check deployment
kubectl get pods -n task-api
kubectl describe deployment task-api -n task-api

# View logs
kubectl logs -f deployment/task-api -n task-api

# Port forward for local access
kubectl port-forward svc/task-api-service 8080:80 -n task-api

# Scale manually
kubectl scale deployment task-api --replicas=5 -n task-api

# Cleanup
kubectl delete namespace task-api
```

## Learning Philosophy

This project is designed for hands-on practice **without AI assistance** during exercises:
- Type commands manually to build muscle memory
- Break things intentionally, then troubleshoot
- Time yourself on exercises to track improvement
- Document learnings in PROGRESS.md

**Study Resources:**
- [DEVSECOPS-ROADMAP.md](DEVSECOPS-ROADMAP.md): 24-week curriculum with concepts, readings, interview questions
- [HANDS-ON-EXERCISES.md](HANDS-ON-EXERCISES.md): 44 practical exercises grouped by topic

## Security Considerations

**Application Security:**
- Non-root user in containers (UID 1000)
- Read-only root filesystem where possible
- No hardcoded secrets (use environment variables)
- SQL injection protection via SQLAlchemy ORM
- Input validation on API endpoints

**Infrastructure Security:**
- Container image scanning (Trivy)
- Dependency vulnerability scanning (Safety, Snyk)
- SAST scanning (Bandit)
- K8s NetworkPolicies for pod isolation
- PodSecurityPolicies and RBAC
- Secrets encryption at rest

## Monitoring & Observability

**Metrics (Prometheus):**
- Application: Request rate, error rate, latency
- System: CPU, memory, disk, network
- Database: Connection pool, query performance

**Logs:**
- Structured JSON logging recommended
- Rotation: 10MB max, keep 10 backups
- Location: `logs/app.log`

**Dashboards (Grafana):**
- System metrics
- Application performance
- Database health
- Business metrics (tasks created/completed)

## Common Issues & Solutions

**Database Connection Failed:**
- Check DATABASE_URL environment variable
- Verify PostgreSQL is running: `docker-compose ps`
- Check network connectivity between containers

**Container Exits Immediately:**
- Check logs: `docker logs <container>`
- Verify entrypoint command
- Check for missing dependencies

**K8s Pod CrashLoopBackOff:**
- Check logs: `kubectl logs <pod> -n task-api`
- Describe pod: `kubectl describe pod <pod> -n task-api`
- Verify image exists and is accessible
- Check resource limits

**High Memory Usage:**
- Check for memory leaks in application code
- Review SQLAlchemy session management
- Adjust container resource limits
- Enable connection pooling

## Contributing to This Project

When adding new features or infrastructure:
1. Follow existing patterns (RESTful design, error handling)
2. Add tests for new endpoints (pytest)
3. Update documentation (docstrings, README)
4. Run linters before committing
5. Ensure CI/CD pipeline passes
6. Update K8s manifests for new dependencies

## Interview Preparation

This codebase covers real-world scenarios commonly asked in DevOps interviews:
- CI/CD pipeline design and implementation
- Container orchestration with Kubernetes
- Infrastructure as Code patterns
- Monitoring and alerting strategies
- Security best practices
- Troubleshooting production issues

Practice explaining:
- Why multi-stage Docker builds?
- How does rolling update work?
- What happens during HPA scaling?
- How to achieve zero-downtime deployment?
- How to debug a failing pod?

---

*Remember: The goal is not to complete exercises quickly with AI, but to build deep understanding through manual practice and repetition.*
