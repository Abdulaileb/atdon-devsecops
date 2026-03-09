# Rebecca's DevSecOps Mastery Journey 🚀

> **Mission**: Transform from DevOps beginner to job-ready professional through hands-on practice, muscle memory, and real-world scenarios.

## 📖 What is This?

This repository is your complete learning environment for mastering **DevSecOps** - from basic Linux commands to advanced Kubernetes orchestration. It contains a production-ready Task Management API that you'll deploy, monitor, secure, and scale using industry-standard tools.

**Key Principle**: Learn by doing, not by watching. Type every command yourself. Break things. Fix them. Repeat.

## 🎯 What You'll Master

### Core Tools & Technologies
- **Linux & Shell Scripting**: System administration, automation
- **Git & GitHub**: Version control, collaboration workflows
- **Docker**: Containerization, multi-stage builds, optimization
- **Kubernetes**: Orchestration, scaling, high availability
- **CI/CD**: GitHub Actions, automated pipelines
- **Infrastructure as Code**: Terraform for AWS
- **Monitoring**: Prometheus, Grafana, ELK stack
- **Security**: Container scanning, secrets management, hardening

### Real-World Skills
- Troubleshooting production issues
- Zero-downtime deployments
- Disaster recovery
- Performance optimization
- Security best practices
- On-call incident response

## 🏗️ The Application

A production-ready **Task Management REST API** built with Flask and PostgreSQL:

**Features:**
- Full CRUD operations for tasks
- Task filtering by status and priority
- Statistics endpoint
- Health checks for Kubernetes
- Comprehensive error handling
- Structured logging
- PostgreSQL database with migrations

**API Endpoints:**
```
GET    /health              # Health check
GET    /ready               # Readiness check
GET    /api/tasks           # Get all tasks (with filters)
POST   /api/tasks           # Create new task
GET    /api/tasks/:id       # Get specific task
PUT    /api/tasks/:id       # Update task
DELETE /api/tasks/:id       # Delete task
GET    /api/stats           # Task statistics
```

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Docker & Docker Compose
- Git
- A code editor (VS Code recommended)

### Local Setup (5 minutes)

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/rebecca.git
cd rebecca
```

2. **Start the full stack**
```bash
docker-compose up -d
```

3. **Test the API**
```bash
# Create a task
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Learn DevOps", "priority": "high"}'

# Get all tasks
curl http://localhost:5000/api/tasks

# Get statistics
curl http://localhost:5000/api/stats
```

4. **Access monitoring dashboards**
- **Grafana**: http://localhost:3000 (admin/admin)
- **Prometheus**: http://localhost:9090

### Development Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run tests
pytest tests/ -v --cov

# Run linters
ruff check .
black --check .
isort --check-only .

# Start application locally
python app.py
```

## 📚 Learning Path

### **Phase 1: Foundation (Weeks 1-4)**
Start here if you're new to DevOps.

**Focus**: Linux fundamentals, shell scripting, Git workflows

**Resources**:
- Read: DEVSECOPS-ROADMAP.md - Weeks 1-4
- Practice: HANDS-ON-EXERCISES.md - Exercises 1-9
- Goal: Be comfortable with terminal, write bash scripts, use Git confidently

### **Phase 2: Containerization (Weeks 5-6)**
Learn Docker from basics to advanced.

**Focus**: Dockerfile optimization, networking, volumes, docker-compose

**Practice**:
- Containerize the Task API from scratch
- Optimize image size to <200MB
- Set up multi-container applications
- Exercises 10-14

### **Phase 3: CI/CD (Weeks 7-8)**
Automate everything.

**Focus**: GitHub Actions, testing, security scanning, deployment automation

**Practice**:
- Build CI/CD pipeline from scratch
- Implement blue-green deployment
- Add security scanning
- Exercises 15-18

### **Phase 4: Kubernetes (Weeks 9-12)**
Container orchestration at scale.

**Focus**: Pods, Deployments, Services, Ingress, Scaling, Troubleshooting

**Practice**:
- Deploy Task API to Kubernetes
- Implement auto-scaling
- Configure monitoring
- Troubleshoot common issues
- Exercises 19-24

### **Phase 5: Infrastructure & Monitoring (Weeks 13-16)**
Automate infrastructure and observe everything.

**Focus**: Terraform, Prometheus, Grafana, logging

**Practice**:
- Provision AWS infrastructure with Terraform
- Set up complete monitoring stack
- Create dashboards and alerts
- Exercises 25-32

### **Phase 6: Security (Weeks 17-18)**
Secure all layers.

**Focus**: Container security, secrets management, compliance

**Practice**:
- Harden Docker images
- Implement secrets rotation
- Set up security scanning
- Exercises 33-36

### **Phase 7: Real-World & Interview Prep (Weeks 19-24)**
Production scenarios and job readiness.

**Focus**: Incident response, system design, interview questions

**Practice**:
- Troubleshoot production incidents
- Design scalable systems
- Complete end-to-end projects
- Answer 50+ interview questions
- Exercises 37-44

## 📁 Project Structure

```
rebecca/
├── app.py                          # Flask application
├── requirements.txt                # Python dependencies
├── Dockerfile                      # Container definition
├── docker-compose.yml              # Local development stack
│
├── tests/
│   └── test_api.py                # Test suite
│
├── k8s/
│   └── deployment.yaml            # Kubernetes manifests
│
├── .github/
│   ├── workflows/
│   │   └── ci-cd.yml             # GitHub Actions pipeline
│   └── copilot-instructions.md    # AI agent guidelines
│
├── monitoring/
│   └── prometheus.yml             # Monitoring configuration
│
├── logs/                          # Application logs (created at runtime)
│
├── DEVSECOPS-ROADMAP.md          # Complete curriculum (24 weeks)
├── HANDS-ON-EXERCISES.md         # 44 practice exercises
└── README.md                      # This file
```

## 🎓 Study Approach

### Daily Routine (3-4 hours)

**Morning (1 hour)**: Theory
- Read documentation or book chapter
- Study concepts from DEVSECOPS-ROADMAP.md
- Watch tutorial videos (optional)

**Afternoon (2 hours)**: Hands-On Practice
- Pick an exercise from HANDS-ON-EXERCISES.md
- Type commands manually (no copy-paste!)
- Break things intentionally
- Troubleshoot and fix
- Document learnings

**Evening (30 mins)**: Review & Prepare
- Review interview questions
- Update PROGRESS.md
- Plan tomorrow's exercise

### Practice Rules

1. **Type, don't copy**: Build muscle memory
2. **Break intentionally**: Learn troubleshooting
3. **Time yourself**: Track improvement
4. **No AI during exercises**: Build problem-solving skills
5. **Document everything**: Keep PROGRESS.md updated

### When to Use AI

✅ **Use AI for**:
- Understanding concepts after trying yourself
- Code reviews and improvements
- Exploring alternative approaches
- Debugging after you've attempted independently

❌ **Don't use AI for**:
- Completing exercise solutions
- Typing commands for you
- Skipping learning struggles
- Quick answers without understanding

## 🔧 Common Commands Cheat Sheet

### Docker
```bash
# Build image
docker build -t task-api:v1 .

# Run container
docker run -d -p 5000:5000 --name task-api task-api:v1

# View logs
docker logs -f task-api

# Execute into container
docker exec -it task-api bash

# Docker Compose
docker-compose up -d
docker-compose down -v
docker-compose logs -f app
```

### Kubernetes
```bash
# Apply manifests
kubectl apply -f k8s/

# Get resources
kubectl get pods -n task-api
kubectl get deployments -n task-api
kubectl get services -n task-api

# Describe resource
kubectl describe pod <pod-name> -n task-api

# View logs
kubectl logs -f deployment/task-api -n task-api

# Execute into pod
kubectl exec -it <pod-name> -n task-api -- bash

# Scale deployment
kubectl scale deployment task-api --replicas=5 -n task-api

# Port forward
kubectl port-forward svc/task-api-service 8080:80 -n task-api
```

### Testing
```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=. --cov-report=html

# Run specific test
pytest tests/test_api.py::test_create_task -v
```

## 🎯 Milestones & Goals

Track your progress:

- [ ] **Week 4**: Comfortable with Linux, created 5 bash scripts
- [ ] **Week 6**: Containerized 3 applications successfully
- [ ] **Week 8**: Built complete CI/CD pipeline
- [ ] **Week 12**: Deployed and scaled apps on Kubernetes
- [ ] **Week 16**: Provisioned infrastructure with Terraform
- [ ] **Week 18**: Implemented security best practices
- [ ] **Week 24**: Completed all 44 exercises, ready for interviews

## 📊 Progress Tracking

Create your own `PROGRESS.md`:

```markdown
# My DevSecOps Journey

## Week 1 (Feb 26 - Mar 4, 2026)
### Completed
- ✅ Exercise 1: File System Operations (20 mins)
- ✅ Exercise 2: Monitoring Script (45 mins)

### Challenges
- Struggled with cron syntax
- Learned about log rotation

### Next Week
- Complete bash scripting exercises
- Start Git workflow practice

## Week 2
...
```

## 🎤 Interview Preparation

### Topics Covered
- ✅ Linux system administration
- ✅ Docker & containers
- ✅ Kubernetes orchestration
- ✅ CI/CD pipelines
- ✅ Infrastructure as Code
- ✅ Monitoring & observability
- ✅ Security best practices
- ✅ Production troubleshooting

### Practice Questions
See DEVSECOPS-ROADMAP.md for **50+ real interview questions** with detailed answers.

### Mock Interviews
By Week 20, you should be able to:
- Design a highly available architecture
- Troubleshoot production incidents
- Explain your CI/CD pipeline decisions
- Demonstrate security best practices
- Walk through your monitoring strategy

## 🤝 Contributing

Found a bug? Have a suggestion?

1. Create an issue
2. Fork the repository
3. Make your changes
4. Submit a pull request

## 📖 Additional Resources

### Books
1. "The Phoenix Project" - DevOps culture
2. "The DevOps Handbook" - Best practices
3. "Kubernetes Up & Running" - K8s deep dive
4. "Site Reliability Engineering" - Google's SRE practices

### Courses
- Linux Foundation: Introduction to Linux (Free)
- KodeKloud: Docker & Kubernetes
- A Cloud Guru: AWS Certified Solutions Architect
- HashiCorp Learn: Terraform tutorials

### Communities
- r/devops
- DevOps community on Discord
- CNCF Slack
- Local DevOps meetups

## 🏆 Success Stories

Track your wins:
- First successful Docker build
- First deployment to Kubernetes
- First production troubleshooting
- First complete CI/CD pipeline
- First infrastructure as code

## 💬 Need Help?

- **Conceptual questions**: After trying yourself, use DEVSECOPS-ROADMAP.md
- **Stuck on exercise**: Break it into smaller steps
- **Production issues**: Check "Common Issues" in copilot-instructions.md
- **Career guidance**: Connect with DevOps community

## 📝 License

MIT License - Feel free to use for your learning journey!

---

## ⭐️ Remember

> "I hear and I forget. I see and I remember. I do and I understand." - Confucius

**Your path**: Read → Practice → Break → Fix → Master → Teach

**Start today**: `docker-compose up -d` and begin with Exercise 1!

Good luck on your DevSecOps journey! 🚀

---

**Last Updated**: February 2026
**Maintained by**: Rebecca (Learning DevSecOps)
**Status**: Active Learning Project
