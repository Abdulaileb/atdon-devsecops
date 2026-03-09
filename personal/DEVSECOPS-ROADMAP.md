# DevSecOps Mastery Roadmap - From Zero to Hero

> **Misson**: Master DevSecOps fundamentals through hands-on practice, no AI assistance. Build muscle memory by doing.

## 🎯 Learning Philosophy
- **70% Practice | 20% Reading | 10% Theory**
- Type every command manually - no copy/paste initially
- Break things intentionally, then fix them
- Document your learnings in your own words

---

## 📚 Phase 1: Foundation (Weeks 1-4)

### 1.1 Linux Fundamentals
**Study Resources:**
- Linux Command Line Basics (linuxjourney.com)
- "The Linux Command Line" by William Shotts (first 10 chapters)

**Core Concepts to Master:**
```bash
# File System & Navigation
pwd, ls, cd, mkdir, rmdir, rm, cp, mv, touch, find, locate

# File Content
cat, less, more, head, tail, grep, awk, sed

# Permissions & Ownership
chmod, chown, chgrp, umask, sudo

# Process Management
ps, top, htop, kill, killall, bg, fg, jobs, &, nohup

# Networking
ifconfig, ip, ping, netstat, ss, curl, wget, telnet, nc

# System Info
uname, df, du, free, uptime, whoami, hostname
```

**Hands-On Exercises:**
1. Create directory structure: `/opt/app/{logs,config,data,backups}`
2. Set permissions: app owner, group readable, no public access
3. Create a script that monitors disk usage and logs to file
4. Find all `.log` files modified in last 24 hours
5. Use `grep` to extract error patterns from logs

**Interview Questions:**
1. Explain the difference between soft link and hard link
2. How do you find processes consuming most CPU/memory?
3. What is the difference between `chmod 755` and `chmod 644`?
4. How do you check open ports on a Linux system?
5. Explain inode and how to check inode usage

---

### 1.2 Shell Scripting (Bash)
**Study Resources:**
- "Advanced Bash-Scripting Guide" (tldp.org)
- ShellCheck for script validation

**Core Concepts:**
```bash
# Variables & Input
#!/bin/bash
VARIABLE="value"
read -p "Enter name: " NAME
echo "Hello $NAME"

# Conditionals
if [ condition ]; then
    # code
elif [ condition ]; then
    # code
else
    # code
fi

# Loops
for i in {1..10}; do echo $i; done
while [ condition ]; do
    # code
done

# Functions
function deploy_app() {
    local env=$1
    echo "Deploying to $env"
}

# Error Handling
set -euo pipefail  # Exit on error, undefined vars, pipe failures
trap 'echo "Error on line $LINENO"' ERR
```

**Practice Projects:**
1. **Backup Script**: Tar application files with timestamp, keep last 7 backups
2. **Health Check Script**: Check if app is running, restart if down, send alert
3. **Log Rotator**: Archive logs older than 7 days, compress them
4. **Deployment Script**: Pull code, install deps, restart service, rollback on failure
5. **System Report**: Generate daily report (CPU, memory, disk, top processes)

**Interview Questions:**
1. What does `set -euo pipefail` do and why is it important?
2. How do you debug a bash script?
3. Difference between `$@` and `$*`?
4. How to make a script idempotent?
5. How do you handle secrets in shell scripts?

---

### 1.3 Version Control - Git
**Study Resources:**
- "Pro Git" book (free online)
- Git branching visualization: learngitbranching.js.org

**Core Concepts:**
```bash
# Basic Workflow
git init / git clone
git add / git commit
git push / git pull
git status / git log / git diff

# Branching Strategy
git branch / git checkout -b feature/new-feature
git merge / git rebase
git cherry-pick

# Advanced
git stash / git stash pop
git reset --soft/--mixed/--hard
git revert
git bisect (find bug introduction point)
git reflog (recover lost commits)

# Collaboration
git fetch / git pull --rebase
git merge --no-ff
feature branches, release branches, hotfix branches
```

**Git Workflow to Practice:**
```
main (production)
  ↓
develop (integration)
  ↓
feature/user-auth
feature/payment-gateway
hotfix/security-patch
```

**Hands-On Exercises:**
1. Create repo with proper `.gitignore` for Python
2. Practice GitFlow: main → develop → feature → merge with conflicts
3. Use interactive rebase to squash commits
4. Practice git bisect to find a breaking commit
5. Recover accidentally deleted branch using reflog

**Interview Questions:**
1. Explain Git branching strategies (GitFlow, GitHub Flow, Trunk-Based)
2. Difference between `git merge` and `git rebase`?
3. How to undo the last commit (3 different ways)?
4. What are git hooks and how would you use them?
5. How to resolve merge conflicts?

---

## 🔧 Phase 2: Core DevOps Tools (Weeks 5-8)

### 2.1 Docker & Containerization
**Study Resources:**
- Docker official documentation
- "Docker Deep Dive" by Nigel Poulton

**Core Concepts:**
```dockerfile
# Dockerfile Best Practices
FROM python:3.11-slim AS base
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
USER appuser
CMD ["gunicorn", "app:app"]

# Multi-stage builds
FROM node:18 AS builder
# ... build steps
FROM nginx:alpine
COPY --from=builder /app/dist /usr/share/nginx/html
```

```bash
# Essential Commands
docker build -t app:v1 .
docker run -d -p 8000:8000 --name myapp app:v1
docker exec -it myapp bash
docker logs -f myapp
docker ps / docker ps -a
docker images / docker rmi
docker volume create / docker volume ls
docker network create / docker network ls

# Docker Compose
docker-compose up -d
docker-compose down
docker-compose logs -f
docker-compose ps
```

**Hands-On Exercises:**
1. Containerize the Python app with multi-stage build
2. Create docker-compose.yml with app + PostgreSQL + Redis
3. Implement health checks in Dockerfile
4. Optimize image size (compare slim vs alpine vs distroless)
5. Use volumes for persistent data and bind mounts for development
6. Create custom network and connect containers

**Practice Scenarios:**
- App won't start in container but works locally (debug)
- Container keeps restarting (check logs, health checks)
- Out of disk space (clean up images, volumes)
- Environment-specific configs (dev vs prod)

**Interview Questions:**
1. Difference between COPY and ADD in Dockerfile?
2. What are multi-stage builds and why use them?
3. Explain Docker networking modes (bridge, host, none)
4. How do you secure Docker containers?
5. CMD vs ENTRYPOINT?
6. How to debug a container that exits immediately?

---

### 2.2 CI/CD - GitHub Actions
**Study Resources:**
- GitHub Actions official docs
- "Continuous Delivery" by Jez Humble

**Core Concepts:**
```yaml
# .github/workflows/ci.yml
name: CI/CD Pipeline
on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Run tests
        run: |
          pip install pytest
          pytest tests/
      
  security:
    runs-on: ubuntu-latest
    steps:
      - name: Run security scan
        run: |
          pip install bandit safety
          bandit -r src/
          safety check
  
  build:
    needs: [test, security]
    runs-on: ubuntu-latest
    steps:
      - name: Build Docker image
        run: docker build -t myapp:${{ github.sha }} .
      - name: Push to registry
        run: docker push myapp:${{ github.sha }}
  
  deploy:
    needs: build
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    steps:
      - name: Deploy to production
        run: |
          # deployment steps
```

**Pipeline Stages to Master:**
1. **Lint & Format**: Ruff, Black, isort
2. **Test**: pytest, coverage reports
3. **Security Scan**: Bandit, Safety, Trivy
4. **Build**: Docker image build
5. **Push**: To container registry
6. **Deploy**: To target environment

**Hands-On Exercises:**
1. Create CI pipeline: lint → test → security → build
2. Add branch protection rules
3. Implement manual approval for production deploy
4. Cache dependencies to speed up builds
5. Add status badges to README
6. Set up notifications (Slack/email on failure)

**Interview Questions:**
1. Explain CI vs CD vs CD (Continuous Deployment)
2. How do you handle secrets in CI/CD?
3. What is a pipeline artifact?
4. How to rollback a failed deployment?
5. Explain blue-green vs canary deployment

---

### 2.3 Infrastructure as Code - Terraform
**Study Resources:**
- HashiCorp Learn (learn.hashicorp.com)
- "Terraform: Up & Running" by Yevgeniy Brikman

**Core Concepts:**
```hcl
# Provider configuration
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
  backend "s3" {
    bucket = "terraform-state"
    key    = "prod/terraform.tfstate"
    region = "us-east-1"
  }
}

# Variables
variable "environment" {
  type    = string
  default = "dev"
}

# Resources
resource "aws_instance" "app" {
  ami           = data.aws_ami.ubuntu.id
  instance_type = var.environment == "prod" ? "t3.large" : "t3.micro"
  
  tags = {
    Name        = "app-${var.environment}"
    Environment = var.environment
  }
}

# Outputs
output "instance_ip" {
  value = aws_instance.app.public_ip
}

# Modules
module "vpc" {
  source = "./modules/vpc"
  cidr   = "10.0.0.0/16"
}
```

**Commands to Master:**
```bash
terraform init
terraform plan
terraform apply
terraform destroy
terraform fmt
terraform validate
terraform state list
terraform state show
terraform import
terraform taint
terraform workspace list/new/select
```

**Hands-On Exercises:**
1. Create VPC with public/private subnets
2. Launch EC2 instance with security groups
3. Create RDS database with encryption
4. Set up S3 bucket with versioning and lifecycle
5. Create modules for reusable infrastructure
6. Use workspaces for dev/staging/prod

**Interview Questions:**
1. What is Terraform state and why is it important?
2. Explain Terraform lifecycle: init → plan → apply → destroy
3. How do you manage secrets in Terraform?
4. What are Terraform modules and when to use them?
5. Difference between `count` and `for_each`?
6. How to import existing infrastructure?

---

## 🔒 Phase 3: Security (Weeks 9-10)

### 3.1 DevSecOps Practices
**Study Resources:**
- OWASP Top 10
- "DevSecOps" by Glenn Wilson

**Security Layers:**
```
1. Code Security
   ├── Static Analysis (SAST): Bandit, SonarQube
   ├── Dependency Scan: Safety, Snyk, Dependabot
   └── Secrets Detection: git-secrets, TruffleHog

2. Container Security
   ├── Image Scanning: Trivy, Clair, Anchore
   ├── Runtime Security: Falco
   └── Registry Security: Harbor

3. Infrastructure Security
   ├── IAM & RBAC
   ├── Network Security: Security Groups, NACLs
   ├── Encryption: At rest & in transit
   └── Compliance: CIS benchmarks, SOC2

4. Application Security
   ├── Dynamic Analysis (DAST): OWASP ZAP
   ├── API Security: Rate limiting, authentication
   └── Secrets Management: HashiCorp Vault, AWS Secrets Manager

5. Monitoring & Response
   ├── Log Aggregation: ELK, Splunk
   ├── SIEM: Security event monitoring
   └── Incident Response: Playbooks
```

**Hands-On Security Exercises:**
1. Scan code with Bandit, fix high-severity issues
2. Scan Docker image with Trivy, reduce vulnerabilities
3. Implement secrets rotation (database passwords)
4. Set up SSL/TLS for application
5. Configure security headers (CSP, HSTS, X-Frame-Options)
6. Implement rate limiting and DDoS protection
7. Set up WAF rules (AWS WAF or ModSecurity)

**Security Interview Questions:**
1. Explain the Principle of Least Privilege
2. How do you secure secrets in CI/CD pipelines?
3. What is the difference between SAST and DAST?
4. How do you handle a security vulnerability in production?
5. Explain defense in depth strategy
6. What is a CVE and how do you track them?

---

## 📊 Phase 4: Monitoring & Observability (Weeks 11-12)

### 4.1 Monitoring Stack
**Study Resources:**
- "Observability Engineering" by Charity Majors
- Prometheus & Grafana docs

**The Three Pillars:**
```
1. Metrics (Prometheus + Grafana)
   ├── System: CPU, memory, disk, network
   ├── Application: Request rate, errors, latency (RED method)
   └── Business: User signups, transactions, revenue

2. Logs (ELK Stack or Loki)
   ├── Centralized logging
   ├── Structured logging (JSON)
   └── Log levels: DEBUG, INFO, WARN, ERROR

3. Traces (Jaeger or Tempo)
   ├── Distributed tracing
   ├── Service dependencies
   └── Performance bottlenecks
```

**Prometheus Setup:**
```yaml
# prometheus.yml
global:
  scrape_interval: 15s

scrape_configs:
  - job_name: 'app'
    static_configs:
      - targets: ['app:8000']
    
# Alert rules
groups:
  - name: app_alerts
    rules:
      - alert: HighErrorRate
        expr: rate(http_requests_total{status=~"5.."}[5m]) > 0.05
        for: 5m
        annotations:
          summary: "High error rate detected"
```

**Application Instrumentation:**
```python
from prometheus_client import Counter, Histogram, Gauge
import time

REQUEST_COUNT = Counter('http_requests_total', 'Total HTTP requests', ['method', 'endpoint', 'status'])
REQUEST_LATENCY = Histogram('http_request_duration_seconds', 'HTTP request latency')
ACTIVE_CONNECTIONS = Gauge('active_connections', 'Number of active connections')

@REQUEST_LATENCY.time()
def process_request():
    # your code
    REQUEST_COUNT.labels(method='GET', endpoint='/api', status=200).inc()
```

**Hands-On Exercises:**
1. Set up Prometheus + Grafana stack
2. Instrument Python app with metrics
3. Create Grafana dashboards (system + application metrics)
4. Set up alerting rules (PagerDuty, Slack)
5. Implement structured logging (JSON format)
6. Set up log aggregation with ELK or Loki
7. Create alert runbooks for common issues

**Monitoring Interview Questions:**
1. Explain the RED method (Rate, Errors, Duration)
2. What is the USE method for system monitoring?
3. Difference between metrics and logs?
4. How do you prevent alert fatigue?
5. What is an SLO vs SLA vs SLI?
6. How do you monitor microservices?

---

## ☸️ Phase 5: Container Orchestration - Kubernetes (Weeks 13-16)

### 5.1 Kubernetes Fundamentals
**Study Resources:**
- "Kubernetes Up & Running" by Kelsey Hightower
- kubernetes.io/docs
- Kodekloud Kubernetes course

**Core Concepts:**
```yaml
# Pod
apiVersion: v1
kind: Pod
metadata:
  name: app
  labels:
    app: myapp
spec:
  containers:
  - name: app
    image: myapp:v1
    ports:
    - containerPort: 8000
    resources:
      requests:
        memory: "64Mi"
        cpu: "250m"
      limits:
        memory: "128Mi"
        cpu: "500m"
    livenessProbe:
      httpGet:
        path: /health
        port: 8000
      initialDelaySeconds: 30
    readinessProbe:
      httpGet:
        path: /ready
        port: 8000

# Deployment
apiVersion: apps/v1
kind: Deployment
metadata:
  name: app
spec:
  replicas: 3
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 1
  selector:
    matchLabels:
      app: myapp
  template:
    # pod spec here

# Service
apiVersion: v1
kind: Service
metadata:
  name: app-service
spec:
  type: LoadBalancer
  selector:
    app: myapp
  ports:
  - port: 80
    targetPort: 8000

# ConfigMap & Secret
apiVersion: v1
kind: ConfigMap
metadata:
  name: app-config
data:
  database_host: "db.example.com"
---
apiVersion: v1
kind: Secret
metadata:
  name: app-secret
type: Opaque
data:
  db_password: cGFzc3dvcmQ=  # base64 encoded

# Ingress
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: app-ingress
  annotations:
    cert-manager.io/cluster-issuer: "letsencrypt"
spec:
  tls:
  - hosts:
    - app.example.com
    secretName: app-tls
  rules:
  - host: app.example.com
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: app-service
            port:
              number: 80
```

**kubectl Commands to Master:**
```bash
# Cluster Info
kubectl cluster-info
kubectl get nodes
kubectl top nodes

# Workloads
kubectl get pods -A
kubectl describe pod <name>
kubectl logs <pod> -f
kubectl exec -it <pod> -- bash
kubectl port-forward <pod> 8000:8000

# Deployments
kubectl create deployment app --image=myapp:v1
kubectl scale deployment app --replicas=5
kubectl set image deployment/app app=myapp:v2
kubectl rollout status deployment/app
kubectl rollout undo deployment/app
kubectl rollout history deployment/app

# Services & Networking
kubectl get svc
kubectl get ingress
kubectl expose deployment app --port=80 --target-port=8000

# Configuration
kubectl create configmap app-config --from-file=config.json
kubectl create secret generic app-secret --from-literal=password=secret

# Debugging
kubectl describe pod <name>
kubectl logs <pod> --previous
kubectl get events --sort-by='.lastTimestamp'
kubectl debug <pod> -it --image=busybox

# Advanced
kubectl apply -f manifests/
kubectl diff -f deployment.yaml
kubectl api-resources
kubectl explain pod.spec.containers
```

**Hands-On Kubernetes Exercises:**
1. **Local Setup**: Install minikube or kind
2. **Deploy App**: Create Deployment + Service + Ingress
3. **Scaling**: Horizontal Pod Autoscaler (HPA) based on CPU
4. **Config Management**: Use ConfigMaps and Secrets
5. **Storage**: Persistent Volumes for database
6. **Networking**: Network Policies for pod isolation
7. **Helm Charts**: Package app as Helm chart
8. **GitOps**: Set up ArgoCD or Flux
9. **Service Mesh**: Basic Istio setup
10. **Disaster Recovery**: Backup with Velero

**Kubernetes Interview Questions:**
1. What is a Pod? Why not just containers?
2. Explain Deployment vs StatefulSet vs DaemonSet
3. How does a Service discover Pods?
4. What is the difference between ClusterIP, NodePort, LoadBalancer?
5. How does Rolling Update work?
6. What are Init Containers?
7. Explain Pod scheduling (affinity, taints, tolerations)
8. How do you troubleshoot a CrashLoopBackOff?
9. What is an Operator?
10. Explain Kubernetes networking model

---

## ☁️ Phase 6: Cloud Platforms (Weeks 17-20)

### 6.1 AWS Core Services
**Study Resources:**
- AWS Well-Architected Framework
- "AWS Certified Solutions Architect" course
- A Cloud Guru or Udemy courses

**Services to Master:**

**Compute:**
- EC2: Launch instances, security groups, key pairs, user data
- ECS/EKS: Container orchestration
- Lambda: Serverless functions
- Auto Scaling Groups: Horizontal scaling

**Storage:**
- S3: Buckets, versioning, lifecycle policies, static hosting
- EBS: Block storage for EC2
- EFS: Shared file system
- RDS: Managed databases (PostgreSQL, MySQL)

**Networking:**
- VPC: Subnets (public/private), route tables, internet gateway
- Security Groups: Stateful firewall
- NACLs: Network access control lists
- Load Balancers: ALB, NLB, CLB
- Route 53: DNS management

**Security:**
- IAM: Users, groups, roles, policies
- KMS: Key management
- Secrets Manager: Secure secrets storage
- CloudTrail: Audit logging
- GuardDuty: Threat detection

**Monitoring:**
- CloudWatch: Metrics, logs, alarms
- X-Ray: Distributed tracing
- CloudWatch Logs Insights: Log queries

**Infrastructure:**
- CloudFormation: Infrastructure as Code
- Systems Manager: Parameter Store, Session Manager
- ECR: Container registry

**Hands-On AWS Exercises:**
1. **3-Tier Architecture**:
   - VPC with public/private subnets across 2 AZs
   - ALB → EC2 Auto Scaling Group → RDS (multi-AZ)
   - S3 for static assets, CloudFront CDN
   
2. **Serverless API**:
   - API Gateway → Lambda → DynamoDB
   - With authentication (Cognito)
   
3. **CI/CD Pipeline**:
   - CodePipeline → CodeBuild → ECR → ECS
   
4. **Monitoring Setup**:
   - CloudWatch dashboards, alarms
   - SNS for notifications
   - Log aggregation

**AWS Interview Questions:**
1. Explain AWS shared responsibility model
2. Difference between Security Group and NACL?
3. How do you secure an S3 bucket?
4. What is the difference between ECS and EKS?
5. Explain VPC peering vs Transit Gateway
6. How do you implement disaster recovery in AWS?
7. What are AWS service limits and how to increase them?
8. Explain AWS pricing models (On-Demand, Reserved, Spot)

---

## 🎯 Phase 7: Real-World Scenarios & Interview Prep (Weeks 21-24)

### 7.1 Common Production Issues
Practice diagnosing and fixing these scenarios:

**Scenario 1: Application Down**
```
Symptoms: Users can't access the application
Checklist:
□ Check if app container/pod is running
□ Check application logs for errors
□ Verify service/load balancer health checks
□ Check network connectivity
□ Verify DNS resolution
□ Check resource limits (CPU, memory)
□ Review recent deployments (rollback?)
```

**Scenario 2: High Latency**
```
Symptoms: Application is slow
Checklist:
□ Check application metrics (response time)
□ Check database query performance
□ Check network latency
□ Review resource utilization (CPU, memory, disk I/O)
□ Check for N+1 queries
□ Review caching strategy
□ Check for memory leaks
```

**Scenario 3: Deployment Failed**
```
Symptoms: New version won't deploy
Checklist:
□ Check CI/CD pipeline logs
□ Verify Docker image was built successfully
□ Check image registry authentication
□ Review Kubernetes pod events
□ Check resource quotas
□ Verify configuration changes (ConfigMap, Secret)
□ Test rollback procedure
```

**Scenario 4: Security Breach**
```
Symptoms: Suspicious activity detected
Response:
□ Isolate affected systems
□ Preserve evidence (logs, snapshots)
□ Rotate all credentials
□ Review access logs
□ Patch vulnerabilities
□ Implement additional monitoring
□ Document incident for postmortem
```

### 7.2 System Design Questions
Practice designing these systems:

1. **Design a highly available web application**
   - Multi-region deployment
   - Auto-scaling
   - Database replication
   - CDN for static assets
   - Disaster recovery plan

2. **Design a CI/CD pipeline for microservices**
   - Code → Build → Test → Security Scan → Deploy
   - Service dependencies
   - Blue-green or canary deployments
   - Rollback strategy

3. **Design a monitoring solution**
   - Metrics collection (Prometheus)
   - Log aggregation (ELK)
   - Alerting (PagerDuty)
   - Dashboards (Grafana)
   - On-call rotation

### 7.3 Top 50 DevOps Interview Questions

**Git & Version Control:**
1. Explain Git branching strategies
2. How to resolve merge conflicts?
3. What are Git hooks?
4. Difference between git merge and git rebase
5. How to revert a commit?

**Linux & Shell:**
6. How to find and kill a process?
7. Explain file permissions (chmod)
8. What is a cron job?
9. How to debug a bash script?
10. Difference between soft and hard links

**Docker:**
11. Dockerfile best practices
12. Multi-stage builds
13. Docker networking modes
14. How to reduce image size?
15. CMD vs ENTRYPOINT

**Kubernetes:**
16. What is a Pod?
17. Deployment vs StatefulSet
18. How does Service discovery work?
19. Explain Rolling Update
20. How to troubleshoot CrashLoopBackOff?
21. What are Kubernetes Operators?
22. Explain Pod scheduling

**CI/CD:**
23. Explain CI vs CD
24. How to handle secrets in pipelines?
25. Blue-green vs canary deployment
26. How to rollback a deployment?
27. Pipeline optimization strategies

**Infrastructure as Code:**
28. What is Terraform state?
29. Terraform modules - when to use?
30. How to import existing infrastructure?
31. Difference between imperative and declarative IaC

**Cloud (AWS):**
32. Explain AWS shared responsibility model
33. Security Group vs NACL
34. How to secure S3 bucket?
35. VPC design for production app
36. Auto Scaling strategies
37. RDS Multi-AZ vs Read Replicas

**Security:**
38. Principle of Least Privilege
39. How to manage secrets securely?
40. SAST vs DAST
41. Container security best practices
42. How to handle security vulnerabilities?

**Monitoring:**
43. Explain the RED method
44. SLO vs SLA vs SLI
45. How to prevent alert fatigue?
46. Structured logging best practices

**Troubleshooting:**
47. Application won't start in container
48. High CPU usage - how to diagnose?
49. Database connection issues
50. Network latency problems

---

## 📝 Practice Resources

### Hands-On Labs:
1. **KillerCoda** - Free Kubernetes scenarios
2. **AWS Free Tier** - 12 months free services
3. **GitHub Actions** - Free for public repos
4. **Docker Playground** - Free online Docker environment
5. **Katacoda** - Interactive DevOps scenarios

### Books to Read (In Order):
1. "The Phoenix Project" - DevOps culture
2. "The DevOps Handbook" - Practices and principles
3. "Site Reliability Engineering" (Google) - SRE practices
4. "Kubernetes Up & Running" - K8s fundamentals
5. "Terraform: Up & Running" - IaC mastery

### YouTube Channels:
1. TechWorld with Nana
2. DevOps Toolkit
3. KodeKloud
4. AWS re:Invent talks
5. CNCF (Cloud Native Computing Foundation)

### Certifications Path:
1. **Entry**: Linux Foundation Certified IT Associate
2. **Intermediate**: 
   - AWS Certified Solutions Architect Associate
   - Docker Certified Associate
   - HashiCorp Terraform Associate
3. **Advanced**: 
   - Certified Kubernetes Administrator (CKA)
   - AWS Certified DevOps Engineer Professional
   - Certified Kubernetes Security Specialist (CKS)

---

## 📊 Progress Tracking

Create a file `PROGRESS.md` to track your journey:

```markdown
# My DevSecOps Journey

## Week 1-4: Foundation
- [ ] Linux commands (50 essential)
- [ ] 5 bash scripts written
- [ ] Git branching practice (completed 20 exercises)

## Week 5-8: Core Tools
- [ ] Dockerized 3 applications
- [ ] Created 2 CI/CD pipelines
- [ ] Terraform infrastructure for dev environment

...
```

---

## 🎓 Daily Practice Routine

**Morning (1 hour):**
- Read documentation or book chapter
- Take notes in your own words

**Afternoon (2-3 hours):**
- Hands-on practice (type commands, write scripts)
- Break something intentionally, then fix it
- Document what you learned

**Evening (30 minutes):**
- Review interview questions
- Test yourself without looking at answers
- Update progress tracker

**Weekly:**
- Build something end-to-end (mini-project)
- Write a blog post about what you learned
- Review and refactor previous work

---

## 🚀 Next Steps

1. **Set up your learning environment** (tomorrow)
2. **Week 1**: Linux fundamentals - 50 essential commands
3. **Week 2**: Write 5 bash scripts from scratch
4. **Week 3**: Git workflow practice - 100 commits
5. **Week 4**: Linux troubleshooting scenarios

Remember: **Type, don't copy. Break, then fix. Teach others what you learn.**

---

*"The only way to learn DevOps is to do DevOps. There are no shortcuts."*
