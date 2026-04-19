# Senior DevSecOps Engineer Track
## 6-Week Intensive + Interview Readiness

> **Goal**: Move from mid-level to senior-track capability. Master container security, infrastructure as code, Kubernetes operations, and cloud security. Build unshakeable confidence through destroy-and-fix labs. Shift communication from "I learned X" to "I solved Y with impact."

> **Timeline**: 6 weeks (April 1–May 15, 2026)  
> **Daily Commitment**: 4-5 hours hands-on + 1 hour masters coursework  
> **Single Project**: Secure Banking Microservices Platform (build, break, fix, secure)

---

## 🎯 Communication Shift: From Learner to Senior Engineer

### BEFORE (What You Say Now)
```
"I learned Docker..."
"I'm studying Terraform..."
"I understand Kubernetes..."
```

### AFTER (What Senior Engineers Say)
```
"I containerized the payment service, hardened for non-root execution, 
and reduced image size from 850MB to 210MB using multi-stage builds."

"I provisioned the infrastructure with Terraform, implemented least privilege IAM, 
encrypted the state backend, and added tfsec scanning to the pipeline. 
Zero high/critical issues in scanning."

"I deployed the app to Kubernetes with resource limits, liveness/readiness probes, network policies, and tested pod eviction scenarios. Recovery time: 30 seconds."
```

**The Rule**: Every sentence must answer "What did you build/fix/secure?" not "What did you learn?"

---

## 🏗️ The Single Project: Secure Banking Microservices Platform

### Why This Project
1. Real-world architecture (microservices, database, caching, queue, ingress).
2. Forces security thinking at every layer.
3. Tests all your skills: app, container, infra, k8s, cloud, pipeline.
4. Interview-ready demo.

### Architecture
```
┌─────────────────────────────────────────────────────────────┐
│                  Client (Browser/API Client)                 │
└──────────────────────────┬──────────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────────┐
│              AWS ALB (TLS Termination)                       │
└──────────────────────────┬──────────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────────┐
│           Kubernetes Cluster (EKS) - 3 AZ                    │
│  ┌────────────────────────────────────────────────────────┐ │
│  │  Ingress Controller (Nginx)                            │ │
│  └────┬─────────────────────────────────────────────────┬─┘ │
│       │                                                 │    │
│  ┌────▼──────────────┐                    ┌────────────▼──┐ │
│  │ Auth Service      │                    │ Account       │ │
│  │ (JWT validation)  │                    │ Service       │ │
│  │ ─────────────────│                    │ ──────────────│ │
│  │ Pod 1, 2, 3      │                    │ Pod 1, 2, 3   │ │
│  │ Secrets: JWT key │                    │ Secrets: DB   │ │
│  │ ConfigMap: TTL   │                    │ ConfigMap: logging │
│  └────┬─────────────┘                    └────┬──────────┘ │
│       │                                        │              │
│       │           ┌─────────────────┐         │              │
│       └──────────►│ Redis Cache     │◄────────┘              │
│                  │ (Session store) │                         │
│                  └────┬────────────┘                         │
│                       │                                      │
│  ┌────────────────────▼────────────────────┐               │
│  │ Queue (RabbitMQ)                       │               │
│  │ Transaction processing async           │               │
│  └────────────────────┬────────────────────┘               │
│                       │                                      │
└───────────────────────┼──────────────────────────────────────┘
                        │
        ┌───────────────┼───────────────┐
        │               │               │
   ┌────▼────┐    ┌────▼────┐    ┌────▼────┐
   │PostgreSQL│   │PostgreSQL│   │PostgreSQL│
   │Primary   │   │Replica1  │   │Replica2  │
   └──────────┘   └──────────┘   └──────────┘
        (Encrypted, backups, audit logging)

Security Layers:
├─ Network: VPC, subnets, security groups, NACLs
├─ Auth: JWT tokens, RBAC, MFA
├─ Secrets: AWS Secrets Manager, not in code
├─ Data: Encryption at rest (RDS, S3), in transit (TLS)
├─ Container: Non-root user, minimal image, scanned
├─ Infrastructure: IAM least privilege, CloudTrail, GuardDuty
├─ Communication: Signed requests, audit logging
└─ Compliance: CloudTrail logs, security assessments
```

### Services You Build
1. **Auth Service** (Flask/FastAPI) - JWT validation, user roles
2. **Account Service** (Flask/FastAPI) - Account CRUD, balance checks
3. **Transaction Service** (Flask/FastAPI) - Process transfers, audit log
4. **Admin Dashboard** (simple web) - View logs, metrics, alerts

---

## 📅 6-Week Sprint Breakdown

### WEEK 1: Containerization + App Security
**Theme**: "Secure your apps before they leave your laptop"

#### Daily Breakdown

**Day 1: App Security Hardening (Python/Flask)**
- Add secure headers (X-Frame-Options, CSP, HSTS)
- Add input validation + rate limiting
- Add structured logging (JSON, security events)
- Add secrets via environment variables only
- Write 10 unit tests (pytest)

**Deliverable**:
```bash
# Should pass all of these:
pytest tests/ -v --cov
bandit -r app.py -ll
safety check
# All HIGH/CRITICAL issues fixed
```

**Destroy/Fix Drill**:
```bash
# Intentionally introduce:
password="hardcoded_secret" in app.py
invalid_input validation in endpoint
missing rate limit on login endpoint

# Fix all 3 without looking at docs (use logs only)
# Time limit: 20 minutes
```

**Day 2-3: Dockerfile Hardening**
- Multi-stage build (builder + runtime)
- Alpine/slim base image (test both, compare sizes)
- Non-root user (uid 1000, no login shell)
- Health checks (liveness + readiness)
- No secrets in image (use --build-arg or mount)
- Minimal permissions (chmod 500 on app)

**Deliverable**:
```bash
# Image size < 250MB
docker build -t auth-service:1.0 .
docker images | grep auth-service

# Run Trivy
trivy image auth-service:1.0
# Zero HIGH/CRITICAL vulnerabilities

# Verify non-root
docker run auth-service:1.0 whoami
# Output: appuser (not root)

# Test health check
docker run -d auth-service:1.0
docker ps  # Should show "healthy" after 40s
```

**Destroy/Fix Drill**:
```bash
# Intentionally break:
- base image is python:3.11 (full, not slim)
- run app as root
- health check times out
- secrets in environment (hardcoded in Dockerfile)

# Fix all without docs (use error messages)
# Time limit: 30 minutes
```

**Day 4-5: Docker Compose + Local Network Security**
- Multi-container setup (auth, account, db, redis)
- Custom bridge network (not default bridge, which is insecure)
- Health checks with dependencies
- No secrets in compose file (use .env + .gitignore)
- Resource limits (memory, CPU)

**Deliverable**:
```bash
# Compose file works end-to-end
docker-compose up -d
docker-compose ps  # All healthy

# Test network isolation
docker exec auth-service curl http://account-service:5001/health
# Should work (same network)

docker exec auth-service curl http://redis:6379
# Should fail (wrong protocol)
```

**Destroy/Fix Drill**:
```bash
# Intentionally break:
- Health check fails, cascade down
- Account service can't reach database
- Redis misconfigured, services fail to start
- CPU limit too low, container killed

# Fix without restarting everything (use docker-compose logs)
# Time limit: 45 minutes
```

**Day 6-7: Image Scanning + Registry Security**
- Scan all images with Trivy
- Fix identified vulnerabilities (update base, patch deps)
- Tag images correctly (version + git sha)
- Set immutable tags policy (no :latest in prod)
- Document CVE fixes (why, when, impact)

**Deliverable**:
```bash
# All images scanned and pass
trivy image auth-service:1.0.0-abc123
trivy image account-service:1.0.0-abc123
trivy image transaction-service:1.0.0-abc123
# Zero HIGH/CRITICAL

# Registry tagging strategy
# Format: service:version-gitsha
# Example: auth-service:1.0.0-a1b2c3d
```

**Destroy/Fix Drill**:
```bash
# Introduce vulnerable dependency
pip install vulnerable-lib==1.0.0  # Known CVE

# Scan and discover
trivy image auth-service:broken
# Should find HIGH issue

# Fix and verify
pip install vulnerable-lib==1.1.0  # Patched version
trivy image auth-service:fixed
# Should pass
```

#### WEEK 1 CHALLENGE

**Challenge**: Build 3-service setup end-to-end in < 2 hours:
1. Auth service (Flask + JWT)
2. Account service (Flask + DB)
3. Nginx reverse proxy
All containerized, all scanning pass, all health checks pass.

**Scoring**:
- 0 HIGH/CRITICAL vulns: 10 pts
- All health checks pass: 10 pts
- Images < 300MB each: 5 pts
- Explanation video (5 min): 5 pts
- **Total: 30 pts (Must score 25+)**

#### WEEK 1 GOAL
✅ Can containerize any Python app securely  
✅ Can debug container startup failures in 10 minutes  
✅ Can explain why non-root user is critical for security  
✅ Communicate: "Built and hardened 3 microservices. Zero vulnerabilities. Deployment ready."

---

### WEEK 2: Infrastructure as Code + Cloud Security
**Theme**: "Automate and secure infrastructure, make it repeatable"

#### Daily Breakdown

**Day 8: Terraform Foundation**
- VPC (public/private subnets across 3 AZ)
- Security groups (allow-list approach, not 0.0.0.0/0)
- IAM roles + policies (least privilege, one role per service)
- RDS PostgreSQL (encrypted, backed up, no public access)
- Variables + outputs + locals (clean module structure)

**Deliverable**:
```bash
terraform init
terraform plan  # Review changes
terraform apply

# Verify:
aws ec2 describe-security-groups
aws iam list-roles
aws rds describe-db-instances
# All follow least privilege pattern
```

**Destroy/Fix Drill**:
```bash
# Introduce security issues:
- SG allows 0.0.0.0/0 on port 5432 (DB exposed!)
- IAM policy has "Effect": "Allow", "Action": "*"
- RDS encryption disabled

# Scan with tfsec
tfsec . -m SEVERE

# Fix all issues
tfsec . -m SEVERE
# Zero CRITICAL issues
```

**Day 9-10: Remote State + Locking**
- S3 backend for state (encrypted, versioned)
- DynamoDB for state locking
- IAM policy for state bucket (restrict access)
- State file never in git (.gitignore)
- Automatic backup + recovery procedure

**Deliverable**:
```bash
# State backend configured
terraform {
  backend "s3" {
    bucket         = "my-tfstate"
    key            = "prod/terraform.tfstate"
    dynamodb_table = "terraform-locks"
    encrypt        = true
  }
}

# Verify:
aws s3 ls my-tfstate
aws dynamodb list-tables | grep terraform-locks
```

**Destroy/Fix Drill**:
```bash
# Simulate state corruption
# Lock stuck in DynamoDB
# State mismatch with actual infra

# Recover without losing data (real incident!)
# Time limit: 45 minutes
# Document recovery steps
```

**Day 11-12: Secrets Management**
- Secrets in AWS Secrets Manager (not Terraform code)
- Reference secrets in Terraform (aws_secretsmanager_secret_version)
- Rotate secrets on schedule (automate)
- Audit secret access (CloudTrail)
- Document secret lifecycle

**Deliverable**:
```bash
# Secrets stored securely
aws secretsmanager list-secrets

# Terraform references them
resource "aws_db_instance" "primary" {
  db_password = data.aws_secretsmanager_secret_version.db_pass.secret_string
}

# No hardcoded secrets in any files
grep -r "password\|secret\|key" . | grep -v ".tfstate" || echo "Clean!"
```

**Destroy/Fix Drill**:
```bash
# Hardcoded secret in terraform code
# Someone accidentally checks in secret

# Detect and remediate
# Rotate the compromised secret
# Verify no blast radius
```

**Day 13-14: IaC Scanning + Compliance**
- tfsec scanning (security issues)
- Checkov scanning (compliance policies)
- Document every failed check + remediation
- Cost estimation (terraform plan includes costs)
- Tag all resources (Environment, Owner, CostCenter)

**Deliverable**:
```bash
# Zero HIGH/CRITICAL issues
tfsec . -m HIGH
checkov -d . --check CKV_AWS_1,CKV_AWS_3

# All resources tagged
aws ec2 describe-instances | jq '.Reservations[].Instances[].Tags'
```

**Destroy/Fix Drill**:
```bash
# Over-permissive IAM discovered in prod
# Database deletion protection not enabled
# Backup retention too short

# Fix infrastructure without downtime
# Verify backups still valid
```

#### WEEK 2 CHALLENGE

**Challenge**: Provision entire banking platform infra in AWS using Terraform:
1. VPC with 3 AZ, public/private subnets
2. RDS PostgreSQL (primary + read replicas)
3. ElastiCache Redis (multi-AZ)
4. Security groups (IAM least privilege)
5. Secrets Manager (DB password, JWT key)
6. CloudTrail logging enabled
All must pass tfsec + Checkov scanning.

**Scoring**:
- Infra deploys cleanly: 10 pts
- tfsec zero CRITICAL: 10 pts
- Checkov zero CRITICAL: 10 pts
- Secrets managed properly: 5 pts
- All resources tagged: 5 pts
- **Total: 40 pts (Must score 32+)**

#### WEEK 2 GOAL
✅ Can write production-ready Terraform modules  
✅ Can implement least privilege IAM  
✅ Can manage secrets securely  
✅ Can debug IaC scanning failures  
✅ Communicate: "Provisioned secure, scalable infrastructure with Terraform. All security scans pass. Automated backups and compliance checks enabled."

---

### WEEK 3: Kubernetes Operations + Security
**Theme**: "Deploy, scale, secure, and debug in Kubernetes"

#### Daily Breakdown

**Day 15: Kubernetes Basics**
- Create EKS cluster (AWS)
- Deploy a simple Flask app pod
- Create service (ClusterIP, NodePort, LoadBalancer)
- Create ConfigMap and Secret
- Verify connectivity

**Deliverable**:
```bash
# EKS cluster created
aws eks describe-cluster --name banking-platform

# Pod deployed
kubectl get pods

# Service created
kubectl get svc

# Test endpoint
kubectl port-forward svc/auth-service 5000:5000
curl http://localhost:5000/health
# Should return: {"status": "healthy"}
```

**Destroy/Fix Drill**:
```bash
# Pod stuck in CrashLoopBackOff
kubectl logs <pod>  # Debug using logs

# Service not accessible
kubectl describe svc auth-service

# Image pull failed
# Manually fix and redeploy
```

**Day 16-17: Deployment Strategy**
- Deployments with replicas (3 pods minimum)
- Rolling updates (old pods → new pods gradually)
- Readiness + liveness probes
- Resource requests/limits (CPU, memory)
- Pod anti-affinity (spread across nodes)

**Deliverable**:
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: auth-service
spec:
  replicas: 3
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxUnavailable: 1
      maxSurge: 1
  template:
    spec:
      containers:
      - name: auth
        image: auth-service:1.0.0-abc123
        ports:
        - containerPort: 5000
        livenessProbe:
          httpGet:
            path: /health
            port: 5000
          initialDelaySeconds: 10
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /ready
            port: 5000
          initialDelaySeconds: 5
          periodSeconds: 5
        resources:
          requests:
            cpu: 250m
            memory: 256Mi
          limits:
            cpu: 500m
            memory: 512Mi
      affinity:
        podAntiAffinity:
          preferredDuringSchedulingIgnoredDuringExecution:
          - weight: 100
            podAffinityTerm:
              labelSelector:
                matchExpressions:
                - key: app
                  operator: In
                  values:
                  - auth-service
              topologyKey: kubernetes.io/hostname
```

**Destroy/Fix Drill**:
```bash
# Pod evicted (insufficient memory)
# Readiness probe failing (service down)
# Rolling update stuck
# Node went down, pods not rescheduled

# Fix each without manual intervention
```

**Day 18-19: Kubernetes Security**
- Network policies (block all, allow specific)
- Pod security policies (no root, read-only filesystem)
- RBAC (role-based access control)
- Secrets encryption (etcd encryption)
- Service accounts per service

**Deliverable**:
```yaml
# Network Policy: Block all, allow specific
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: auth-to-db
spec:
  podSelector:
    matchLabels:
      app: auth-service
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          app: api-gateway
    ports:
    - protocol: TCP
      port: 5000
  egress:
  - to:
    - podSelector:
        matchLabels:
          app: postgres
    ports:
    - protocol: TCP
      port: 5432
  - to:
    - namespaceSelector: {}
    ports:
    - protocol: TCP
      port: 53  # DNS
    - protocol: UDP
      port: 53

# Pod Security Policy
apiVersion: policy/v1beta1
kind: PodSecurityPolicy
metadata:
  name: restricted
spec:
  privileged: false
  allowPrivilegeEscalation: false
  requiredDropCapabilities:
  - ALL
  volumes:
  - 'configMap'
  - 'emptyDir'
  - 'projected'
  - 'secret'
  - 'downwardAPI'
  - 'persistentVolumeClaim'
  hostNetwork: false
  hostIPC: false
  hostPID: false
  runAsUser:
    rule: 'MustRunAsNonRoot'
  seLinux:
    rule: 'MustRunAs'
  supplementalGroups:
    rule: 'RunAsAny'
  fsGroup:
    rule: 'RunAsAny'
  readOnlyRootFilesystem: false
```

**Destroy/Fix Drill**:
```bash
# Pod running as root (security issue!)
# Network policy too permissive
# RBAC allows over-privileged access
# Secrets stored as ConfigMap (wrong!)

# Detect and fix all violations
# Verify security posture
```

**Day 20-21: Kubernetes Observability + Incident**
- Prometheus (metrics collection)
- Grafana (dashboards)
- Alert rules (high error rate, CPU > 80%)
- Logs aggregation (CloudWatch/ELK)
- Incident response playbook

**Deliverable**:
```bash
# Prometheus scraping metrics
kubectl port-forward svc/prometheus 9090:9090
# Visit: http://localhost:9090

# Grafana dashboards
kubectl port-forward svc/grafana 3000:3000
# Login: admin/admin

# Alert rules firing
kubectl get alertmanagerrules

# Logs aggregated
kubectl logs -f deployment/auth-service
# Or: kubectl logs <pod> --all-containers
```

**Destroy/Fix Drill**:
```bash
# Simulate incident: One service down
# Using Prometheus/logs, determine root cause
# Using Grafana, show when it happened
# Execute playbook to recover
# Verify no data loss
```

#### WEEK 3 CHALLENGE

**Challenge**: Deploy entire 3-service banking app to Kubernetes:
1. Auth service (3 pods, rolling updates)
2. Account service (3 pods, DB connectivity)
3. Transaction service (3 pods, queue processing)
All with:
- Health checks (liveness + readiness)
- Resource limits
- Network policies
- Service accounts
- RBAC
- Metrics collection
- Alerting on failure

Simulate 2 failure scenarios and recover using only kubectl + logs (no manual fixes).

**Scoring**:
- All services deployed + healthy: 10 pts
- Network policies working: 10 pts
- Health checks pass: 5 pts
- RBAC configured: 5 pts
- Metrics/alerts working: 5 pts
- Incident 1 detected + recovered: 5 pts
- Incident 2 detected + recovered: 5 pts
- **Total: 45 pts (Must score 36+)**

#### WEEK 3 GOAL
✅ Can deploy and scale apps in Kubernetes  
✅ Can debug pod failures using logs/metrics  
✅ Can implement network policies  
✅ Can respond to incidents with playbooks  
✅ Communicate: "Deployed microservices to Kubernetes with full security hardening. Network policies restrict traffic. Incident response automated. MTTR under 2 minutes."

---

### WEEK 4: CI/CD Pipeline + Security Gates
**Theme**: "Automate everything, fail security issues early"

#### Daily Breakdown

**Day 22-23: GitHub Actions Pipeline**
- Matrix builds (Python 3.10, 3.11, 3.12)
- Parallel stages (lint, test, security)
- Conditional steps (security scan vs test results)
- Artifacts (coverage, scan reports)
- Status badges (show on README)

**Deliverable**:
```yaml
name: CI Pipeline

on: [push, pull_request]

jobs:
  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - run: pip install ruff black isort
      - run: ruff check .
      - run: black --check .
      - run: isort --check-only .

  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - run: pip install -r requirements.txt pytest pytest-cov
      - run: pytest tests/ -v --cov --cov-report=xml
      - uses: codecov/codecov-action@v3
        with:
          files: ./coverage.xml

  security:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - run: pip install bandit safety
      - run: bandit -r . -f json -o bandit-report.json
      - run: safety check --json > safety-report.json
      - name: Check for HIGH severity
        run: |
          python -c "
          import json
          with open('bandit-report.json') as f:
            data = json.load(f)
            high = [r for r in data['results'] if r['severity'] == 'HIGH']
            if high:
              print(f'Found {len(high)} HIGH issues')
              exit(1)
          "
```

**Destroy/Fix Drill**:
```bash
# Break the pipeline:
# - Failing test
# - Lint error (trailing space)
# - Security issue (hardcoded password)

# Fix without running pipeline (use local tools first)
# Then push and verify pipeline passes
# Time limit: 20 minutes
```

**Day 24-25: Container Security in Pipeline**
- Build image (multi-stage)
- Push to registry (ECR)
- Scan with Trivy (must pass HIGH/CRITICAL)
- Sign image (cosign)
- Deploy only if scan passes

**Deliverable**:
```yaml
name: Build & Push Image

on: [push]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Build image
        run: docker build -t auth-service:${{ github.sha }} .
      
      - name: Scan with Trivy
        uses: aquasecurity/trivy-action@master
        with:
          image-ref: auth-service:${{ github.sha }}
          format: 'sarif'
          output: 'trivy-results.sarif'
          severity: 'CRITICAL,HIGH'
      
      - name: Upload Trivy results
        uses: github/codeql-action/upload-sarif@v2
        with:
          sarif_file: 'trivy-results.sarif'
      
      - name: Login to ECR
        uses: aws-actions/amazon-ecr-login@v1
        with:
          role-to-assume: arn:aws:iam::${{ secrets.AWS_ACCOUNT }}:role/GitHubActionsECR
      
      - name: Push to ECR
        run: |
          docker tag auth-service:${{ github.sha }} \
            ${{ secrets.AWS_ACCOUNT }}.dkr.ecr.us-east-1.amazonaws.com/auth-service:${{ github.sha }}
          docker push ${{ secrets.AWS_ACCOUNT }}.dkr.ecr.us-east-1.amazonaws.com/auth-service:${{ github.sha }}
```

**Destroy/Fix Drill**:
```bash
# Image scan fails (vulnerability found)
# ECR push fails (permission issue)
# Image tag incorrect (deployment fails)

# Diagnose and fix using pipeline logs
```

**Day 26-27: IaC Scanning in Pipeline**
- Terraform plan (generate JSON plan)
- tfsec scanning (detect security issues)
- Checkov scanning (compliance)
- Comment on PR with results
- Block merge if CRITICAL issues

**Deliverable**:
```yaml
name: Terraform Security

on: [pull_request]

jobs:
  scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Setup Terraform
        uses: hashicorp/setup-terraform@v2
      
      - name: Terraform plan
        run: terraform plan -json -out=tfplan.json
      
      - name: Run tfsec
        uses: aquasecurity/tfsec-action@v1.0.0
        with:
          working_directory: '.'
          format: 'sarif'
          output: 'tfsec-results.sarif'
      
      - name: Run Checkov
        uses: bridgecrewio/checkov-action@master
        with:
          directory: .
          framework: terraform
          output_format: sarif
          output_file_path: checkov-results.sarif
      
      - name: Comment PR
        if: github.event_name == 'pull_request'
        uses: actions/github-script@v6
        with:
          script: |
            github.rest.issues.createComment({
              issue_number: context.issue.number,
              owner: context.repo.owner,
              repo: context.repo.repo,
              body: '✅ IaC scanning complete. Review results.'
            })
```

**Destroy/Fix Drill**:
```bash
# Introduce security issues in Terraform
# Pipeline blocks merge
# Fix and push to unblock
```

#### WEEK 4 CHALLENGE

**Challenge**: Build end-to-end CI/CD pipeline:
1. Code push triggers lint + test + security scan
2. All tests pass, scan passes → build Docker image
3. Image scanned, vulnerabilities fixed → push to ECR
4. Infrastructure (Terraform) scanned → approved
5. Deploy to staging (manual approval)
6. Smoke tests pass → ready for prod

Simulate 3 failure scenarios:
- Test fails, pipeline stops ✅
- Security scan finds vulnerability, pipeline stops ✅
- Deployment fails, automatic rollback ✅

**Scoring**:
- Pipeline structure: 10 pts
- All stages executing: 10 pts
- Security gates functioning: 10 pts
- Failure 1 handled: 5 pts
- Failure 2 handled: 5 pts
- Failure 3 handled: 5 pts
- Documentation: 5 pts
- **Total: 50 pts (Must score 40+)**

#### WEEK 4 GOAL
✅ Can design security-first CI/CD pipeline  
✅ Can implement automated security gates  
✅ Can respond to pipeline failures  
✅ Can document and communicate pipeline architecture  
✅ Communicate: "Built automated CI/CD pipeline with security gates. SAST/SCA/container scanning block insecure builds. Zero HIGH vulnerabilities reach production."

---

### WEEK 5: Cloud Security + Monitoring
**Theme**: "See everything, detect anomalies, respond fast"

#### Daily Breakdown

**Day 28-29: AWS CloudTrail + GuardDuty**
- Enable CloudTrail (all API calls logged)
- CloudTrail to S3 (lifecycle policy, encryption)
- Enable GuardDuty (threat detection)
- Set up CloudWatch alerts
- Document compliance requirements

**Deliverable**:
```bash
# CloudTrail enabled
aws cloudtrail describe-trails

# GuardDuty enabled
aws guardduty list-detectors

# Sample queries
aws cloudtrail lookup-events --lookup-attributes AttributeKey=ResourceType,AttributeValue=AWS::IAM::User

# Alerts set up
aws cloudwatch describe-alarms | grep guardduty
```

**Destroy/Fix Drill**:
```bash
# GuardDuty detects suspicious API calls
# Find in logs, determine if real threat
# Document incident response
```

**Day 30-31: Metrics + Observability**
- Prometheus scraping (all services)
- Grafana dashboards (business + security metrics)
- Custom metrics (failed logins, API errors, latency)
- Alert rules (if error_rate > 5%, alert)
- SLO tracking (99.9% uptime)

**Deliverable**:
```yaml
# Prometheus targets
scrape_configs:
  - job_name: 'kubernetes-pods'
    kubernetes_sd_configs:
      - role: pod
    relabel_configs:
      - source_labels: [__meta_kubernetes_pod_annotation_prometheus_io_scrape]
        action: keep
        regex: true

# Alert rules
groups:
- name: security
  rules:
  - alert: HighErrorRate
    expr: rate(http_requests_total{status=~"5.."}[5m]) > 0.05
    for: 5m
    annotations:
      summary: "High error rate detected"
  
  - alert: FailedLoginAttempts
    expr: rate(failed_login_total[5m]) > 10
    for: 1m
    annotations:
      summary: "Brute force attack suspected"
```

**Destroy/Fix Drill**:
```bash
# Metrics spike detected
# Using Grafana, determine which service is slow
# Check logs for errors
# Simulate fix and verify metrics normalize
```

**Day 32: Security Incident Response**
- Document playbooks (incident types)
- Communication protocol (who, when, how)
- Recovery procedures (rollback, restore)
- Post-incident review (5 whys, prevention)

**Deliverable**:
```markdown
# Incident Playbook: Compromised API Key

## Detection
- GuardDuty alert: Unusual API calls from new IP
- CloudTrail shows 10,000 API calls in 10 minutes
- Grafana shows cost spike

## Response (Immediate)
1. Revoke compromised key in AWS Secrets Manager (1 min)
2. Check CloudTrail for damage (2 min)
3. Redeploy services with new key (3 min)
4. Verify logs for unauthorized access (2 min)

## Recovery
1. Restore from last known-good backup if needed
2. Verify database integrity
3. Check financial transactions (was money stolen?)

## Communication
- Alert on-call engineer
- Notify security team
- Prepare statement for leadership

## Post-Incident
1. Why? Key exposed in log file
2. Why? Logging not sanitizing secrets
3. Fix: Add secret masking to logging
4. Verify: Test with intentional secret, confirm it's masked
5. Follow-up: Audit all services for similar issues
```

**Day 33: Audit Logging + Compliance**
- Log all security-relevant events
- User action audit trail
- Database query logging
- Failed authentication attempts
- Privilege escalation (sudo, admin actions)
- Access to sensitive data

**Deliverable**:
```python
# Flask app logging security events
import logging
import json
from datetime import datetime

security_logger = logging.getLogger('security')

@app.before_request
def log_request():
    security_logger.info(json.dumps({
        'timestamp': datetime.utcnow().isoformat(),
        'event': 'api_request',
        'user_id': request.headers.get('X-User-ID'),
        'ip': request.remote_addr,
        'method': request.method,
        'path': request.path,
        'user_agent': request.user_agent.string
    }))

@app.after_request
def log_response(response):
    if response.status_code >= 400:
        security_logger.warning(json.dumps({
            'timestamp': datetime.utcnow().isoformat(),
            'event': 'api_error',
            'status': response.status_code,
            'path': request.path,
            'user_id': request.headers.get('X-User-ID')
        }))
    return response

# Login attempts
@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    user = User.query.filter_by(username=data['username']).first()
    
    if not user or not user.check_password(data['password']):
        security_logger.warning(json.dumps({
            'timestamp': datetime.utcnow().isoformat(),
            'event': 'failed_login',
            'username': data['username'],
            'ip': request.remote_addr
        }))
        return {'error': 'Invalid credentials'}, 401
    
    security_logger.info(json.dumps({
        'timestamp': datetime.utcnow().isoformat(),
        'event': 'successful_login',
        'user_id': user.id,
        'ip': request.remote_addr
    }))
    return {'token': user.generate_token()}
```

**Day 34-35: Architecture Review + Runbook**
- Document entire architecture (diagram)
- Identify single points of failure
- Design for resilience (replication, failover)
- Write runbook (deploy, rollback, disaster recovery)
- Test runbook (actually execute it)

**Deliverable**:
```markdown
# Banking Platform Runbook

## Deployment

### Prerequisites
- AWS credentials configured
- kubectl configured for EKS
- Docker buildx installed

### Deployment Steps

1. Provision infrastructure
   ```bash
   cd infrastructure/
   terraform plan
   terraform apply
   ```

2. Build and push images
   ```bash
   ./scripts/build-push-images.sh
   ```

3. Deploy to Kubernetes
   ```bash
   kubectl apply -f k8s/
   kubectl wait --for=condition=ready pod -l app=auth-service --timeout=300s
   ```

4. Run smoke tests
   ```bash
   ./scripts/smoke-tests.sh
   ```

5. Monitor deployment
   ```bash
   kubectl logs -f deployment/auth-service
   ```

## Rollback

If deployment fails or issues detected:

```bash
# Rollback Kubernetes
kubectl rollout undo deployment/auth-service

# Verify
kubectl get pods
kubectl logs deployment/auth-service

# Check metrics
kubectl port-forward svc/prometheus 9090:9090
# Visit dashboard, verify metrics normalizing
```

## Disaster Recovery

If entire cluster fails:

1. Recreate infrastructure (Terraform)
2. Restore database from backup
3. Redeploy services
4. Verify data integrity
5. Notify stakeholders

**Time to recovery: < 1 hour**

## Escalation

- Infrastructure issues: Infra team (Slack #devops)
- Security issues: Security team (Slack #security)
- Application issues: Development team (Slack #development)
```

#### WEEK 5 GOAL
✅ Can monitor production systems  
✅ Can detect security incidents  
✅ Can respond to incidents using playbooks  
✅ Can explain architecture and recovery procedures  
✅ Communicate: "Implemented comprehensive monitoring and alerting. Detected and resolved 3 security incidents in Q2. MTTR reduced from 4 hours to 15 minutes."

---

### WEEK 6: Capstone + Interview Readiness
**Theme**: "Demonstrate mastery, tell compelling stories"

#### Daily Breakdown

**Day 36-37: Build from Scratch**
Challenge: In 8 hours, build entire infrastructure + deploy app + run security scans:
1. Write Dockerfile (from scratch, no copy-paste)
2. Write docker-compose (local setup)
3. Write Terraform (AWS infrastructure)
4. Write Kubernetes manifests (EKS deployment)
5. Write GitHub Actions (CI/CD pipeline)
6. Deploy to EKS
7. Run Trivy scan
8. Verify all security checks pass

**Metrics**:
- All security scans pass: You're ready
- 1 scan fails: Diagnosis in 10 minutes
- Multiple scans fail: Not senior-ready yet, more practice needed

**Day 38: Architecture Walkthrough**
Record 15-minute video explaining:
1. Architecture overview (show diagram)
2. Security decisions (why this, not that?)
3. Deployment process (what happens on git push?)
4. Incident response (what if X fails?)
5. Trade-offs (cost vs security, latency vs reliability)

**Script outline**:
```
"This is a microservices banking platform with 3 services: 
Auth handles JWT validation. Account manages account CRUD. 
Transaction processes transfers.

Security-wise, we use Kubernetes network policies to block 
cross-service traffic except where needed. Each service is 
non-root in Docker. IAM roles follow least privilege. 
Database is encrypted at rest and in transit. 
State management uses S3 with encryption and DynamoDB locking.

On deployment, GitHub Actions triggers our pipeline. 
We static-analyze the code, run tests, scan dependencies, 
build and scan Docker images, scan infrastructure as code. 
Only if all pass do we deploy to staging. 
Manual approval is required for production.

If a pod crashes, Kubernetes automatically restarts it. 
If a node fails, pods are rescheduled. 
If a service is misconfigured, the integration tests catch it. 
For database failure, we have read replicas and backups.

Trade-offs: We chose Kubernetes for auto-scaling and resilience 
over simpler solutions because we expect variable load. 
We chose to encrypt everything, even at performance cost, 
because data security is critical in banking."
```

**Day 39-40: Interview Scenarios**
Practice 10 scenario questions (record yourself answering):

1. **"Walk me through your deployment process."**
   - Answer: Git push → GitHub Actions runs CI/CD → if all pass, deploys to staging → manual approval → deploys to prod with rolling updates. Rollback available if health checks fail.

2. **"What's the worst security issue you found and fixed?"**
   - Answer: Hardcoded database password in Terraform. Impact: Anyone with repo access could compromise prod. Fix: Moved to AWS Secrets Manager, rotated password, audited all commits for similar issues.

3. **"How do you handle a pod that keeps crashing?"**
   - Answer: `kubectl logs <pod>` to see error. If it's a health check timeout, increase `initialDelaySeconds`. If it's an out-of-memory error, increase `memory.limits`. If it's an image pull error, verify the image exists and ECR credentials are correct.

4. **"You pushed code with a vulnerability. It got caught in the pipeline. Now what?"**
   - Answer: Fix the vulnerability locally, run security scans locally to verify fix, push to new branch, create PR, wait for CI/CD, merge when all checks pass.

5. **"A service in production is down. Customers can't access it. What do you do?"**
   - Answer: Check pod status (`kubectl get pods`). If crashed, check logs. If it's a dependency (DB), check that. Immediate action: Rollback to last known-good version. Long-term: Post-mortem to prevent recurrence.

6. **"How do you ensure your infrastructure is secure?"**
   - Answer: IAM least privilege (services only get permissions they need). Network policies (pods can't talk unless explicitly allowed). Secrets in AWS Secrets Manager (never in code). CloudTrail + GuardDuty (detect anomalies). Regular security scans (tfsec, Checkov, Trivy).

7. **"Cost is spiking. Investigate."**
   - Answer: Check AWS Cost Explorer (which service consuming most?). Check pod resource usage. Check if there's a runaway process. Scale down if over-provisioned. Set up pod auto-scaling based on CPU.

8. **"You need to scale from 3 pods to 30 pods. What do you do?"**
   - Answer: Kubernetes Horizontal Pod Autoscaler (HPA) handles this automatically. Set `targetCPUUtilizationPercentage: 70`. If CPU > 70%, scale up. Can also use `kubectl scale deployment auth-service --replicas=30`.

9. **"A team member accidentally deleted a database snapshot. Recover it."**
   - Answer: Check RDS automated backups (AWS keeps 7 days by default). Restore from backup to a new instance. Verify data integrity. Swap endpoint. Update documentation.

10. **"How do you test disaster recovery?"**
    - Answer: Monthly drill where we actually test recovery procedures. Simulate infrastructure failure, execute runbook, measure recovery time, document lessons learned.

**Day 41: Portfolio Documentation**
Create comprehensive README for your project:
- Architecture diagram
- Deployment instructions
- Security implementation details
- Monitoring setup
- Incident response procedures
- Performance benchmarks
- Cost analysis

**Day 42: Final Review + Celebration**
- Review all 6 weeks of work
- Check off all checklist items
- Record 5-minute "wins" summary
- Update LinkedIn + portfolio
- Prepare for interviews

---

## 📊 Week-by-Week Checklist

### WEEK 1: Containerization ✅
- [x] Python app hardened (input validation, headers, logging, tests)
- [x] Dockerfile optimized (multi-stage, non-root, health checks)
- [x] docker-compose working (local, network, volumes, secrets)
- [x] Trivy scanning passing (zero HIGH/CRITICAL)
- [x] 3 destroy/fix drills completed

### WEEK 2: Infrastructure ✅
- [x] Terraform VPC + subnets + SG + IAM
- [x] Remote state configured (S3 + DynamoDB)
- [x] Secrets management (AWS Secrets Manager)
- [x] tfsec + Checkov passing
- [x] State backup + recovery tested

### WEEK 3: Kubernetes ✅
- [x] EKS cluster deployed
- [x] Services deployed with health checks
- [x] Rolling updates working
- [x] Network policies restricting traffic
- [x] RBAC configured
- [x] 2 incident scenarios resolved

### WEEK 4: CI/CD ✅
- [x] GitHub Actions pipeline (lint → test → security → build → deploy)
- [x] SAST scanning (Bandit)
- [x] SCA scanning (Safety)
- [x] Container scanning (Trivy)
- [x] All security gates working
- [x] 3 failure scenarios handled

### WEEK 5: Cloud Security ✅
- [x] CloudTrail + GuardDuty enabled
- [x] Prometheus + Grafana dashboards
- [x] 4+ alert rules configured
- [x] Incident response playbooks written
- [x] Audit logging implemented

### WEEK 6: Capstone ✅
- [x] Built from scratch (8 hours)
- [x] Architecture video recorded (15 min)
- [x] 10 interview scenarios recorded
- [x] Portfolio documentation complete
- [x] LinkedIn updated

---

## 💬 Communication: Senior Engineer Language

### Interview Tell: Before vs After

**BEFORE** (Junior):
"I learned how to use Docker. I studied Terraform. I understand Kubernetes security."

**AFTER** (Senior):
"I containerized the banking platform with hardened security: non-root user, minimal Alpine base, health checks for Kubernetes probes, secrets managed via AWS Secrets Manager, not in code. Trivy scanning blocks any high-risk vulnerabilities before deployment.

I provisioned infrastructure with Terraform following least privilege IAM. Database encryption, state backend locking, network segmentation with security groups. tfsec/Checkov scanning ensures policy compliance.

I deployed to Kubernetes with rolling updates, network policies blocking cross-service traffic unless explicitly allowed, and pod security policies. Automated incident response: if a service goes down, HPA scales, health checks trigger restarts, and logs tell us exactly what happened. Recovery time under 2 minutes.

The entire pipeline is automated in GitHub Actions. Code push triggers: lint checks, unit tests, security scanning (Sast/SCA), Dockerfile build and image scan, infrastructure scanning, then deployment. Security gates block anything risky. This prevents incidents before they happen."

---

## 🎯 Success Criteria

By end of Week 6, you will have demonstrated:

1. **Technical Excellence**
   - Can containerize, secure, and deploy any app
   - Can provision secure cloud infrastructure
   - Can operate Kubernetes in production
   - Can design and implement CI/CD pipelines
   - Can respond to security incidents

2. **Engineering Confidence**
   - No longer hesitate on how to start
   - Familiar with failure modes and recovery
   - Know your tools deeply, not just surface-level
   - Can debug issues using only logs and metrics

3. **Communication Excellence**
   - Can walk through architecture without notes
   - Can explain every security decision
   - Can communicate impact (cost saved, incidents prevented, uptime improved)
   - Can teach others (mentoring junior engineers)

4. **Interview Readiness**
   - Can answer scenario questions with confidence
   - Can discuss trade-offs intelligently
   - Can show tangible portfolio with real work
   - Can convincingly position yourself as mid-level moving to senior

---

## 📝 Daily Log Template

Copy this and fill it daily:

```
## Day [X] - [Date]

**Theme**: [Week theme]

**What I Built**:
- [Feature/control added]
- [Security improvement made]

**Destroy/Fix Drill**:
- **Issue**: [What did I break?]
- **Root Cause**: [Why it broke]
- **Resolution**: [How I fixed it]
- **Time to Debug**: [mins]
- **Lesson**: [What I learned]

**Metrics**:
- Security scans: [# passed/failed]
- Tests passed: [#]
- Deployments successful: [#]
- Incidents resolved: [#]

**Confidence Level**: [1-10]

**Blockers**:
- [If any]

**Tomorrow's Focus**:
- [What's next?]
```

---

## Immediate Action Plan (Start Today)

Use this section when you feel scattered. Do this exactly for the next 14 days.

### 1) Today Plan (5 Hours, Zero Guesswork)

**Block A (60 min): Linux + Observability Fundamentals**
1. Read command outputs, not command syntax first.
2. Run and explain each command aloud:
  - `ss -tulnp`
  - `ps aux --sort=-%cpu | head`
  - `journalctl -n 100 --no-pager`
  - `df -h` and `free -m`
3. Write one page: "If service is down, my Linux triage order is..."

**Block B (90 min): App Security in Python/Flask**
1. Add or review input validation in one endpoint.
2. Add or review security headers.
3. Add one structured security log event.
4. Run local checks:
  - `pytest tests/ -v`
  - `bandit -r . -ll`

**Block C (90 min): Container Security**
1. Build image and inspect size.
2. Verify non-root user and health check.
3. Run Trivy scan and fix one issue.
4. Rebuild and verify clean output.

**Block D (60 min): Terraform + Cloud Security**
1. Run `terraform plan` and read every change.
2. Run `tfsec` and fix at least one finding.
3. Verify IAM/SG least privilege assumption in your files.

**Block E (40 min): Teach-Back + Notes**
1. Record a 5-minute voice explanation:
  - What I built
  - What I broke
  - What I fixed
  - What security risk was reduced
2. Update the Daily Log Template.

### 2) What to Read (And In What Order)

Read in this order to reinforce build steps:
1. Linux troubleshooting docs/man pages for process/network/log triage.
2. Flask security basics (input validation, headers, auth boundaries).
3. Docker hardening docs (non-root, slim image, health checks).
4. Terraform AWS provider docs for IAM/SG/RDS configuration.
5. Kubernetes docs for probes, rolling updates, NetworkPolicy.
6. AWS security docs (IAM best practices, CloudTrail, GuardDuty).

### 3) How to Read (Epistemology Method)

Do not read passively. Use this framework on every doc section:

1. **Claim**: What is the author saying is true?
2. **Mechanism**: Why does it work technically?
3. **Evidence**: What command/output proves it?
4. **Failure Case**: How does it break?
5. **Boundary**: When should I not use this pattern?
6. **Transfer**: Where can I reuse this in my project today?

Use this note template while reading:

```text
Topic:
Claim:
Mechanism:
Proof command:
Expected output:
Failure mode:
Fix path:
Reuse in project:
```

### 4) Compounding Practice Ladder (Builds On Itself)

Always practice in this sequence so each layer depends on the previous one:

1. **Linux Layer**: process, port, log, disk, memory triage.
2. **App Layer**: secure endpoint behavior and structured logs.
3. **Container Layer**: package app, harden runtime, scan image.
4. **IaC Layer**: provision secure infra with least privilege.
5. **Kubernetes Layer**: deploy, probe, scale, isolate traffic.
6. **Cloud Security Layer**: audit trails, detection, alerting, response.
7. **Pipeline Layer**: enforce all checks before deployment.

If one layer fails, do not skip upward. Fix the broken layer first.

### 5) 14-Day Step-by-Step Execution

**Days 1-2 (Linux + AppSec)**
1. Triage commands from memory.
2. Endpoint validation + security headers.
3. Bandit fixes and test pass.

**Days 3-4 (Docker + Scan)**
1. Harden Dockerfile.
2. Add health checks and non-root user.
3. Trivy scan to zero high/critical.

**Days 5-6 (Terraform Security)**
1. VPC/SG/IAM review and tighten policies.
2. tfsec fixes.
3. Validate state handling approach.

**Days 7-8 (Kubernetes Reliability)**
1. Deploy with readiness/liveness probes.
2. Add resource limits.
3. Trigger one CrashLoopBackOff and recover.

**Days 9-10 (Kubernetes Security)**
1. Add one NetworkPolicy.
2. Add service account/RBAC minimums.
3. Validate pod security posture.

**Days 11-12 (Cloud Security Controls)**
1. CloudTrail event review.
2. GuardDuty alert flow walkthrough.
3. Draft a mini incident response checklist.

**Days 13-14 (Pipeline Enforcement)**
1. Add or tighten security gates in CI.
2. Fail build on one intentional issue.
3. Fix and pass all stages end-to-end.

### 6) Weekly Challenges (Break, Fix, Explain)

At the end of each week, run this 90-minute challenge:
1. Break one app security control.
2. Break one infra security control.
3. Break one deployment/runtime control.
4. Recover all three with logs and commands only.
5. Explain root cause and prevention in 5 minutes.

Scoring:
1. Root cause accuracy (0-5)
2. Recovery speed (0-5)
3. Security correctness of fix (0-5)
4. Clarity of explanation (0-5)
5. Total >= 16 means you are progressing correctly.

### 7) Daily Non-Negotiables (Confidence Engine)

1. First 30 minutes: no AI.
2. One build task completed.
3. One break/fix drill completed.
4. One teach-back recording completed.
5. One line added to your achievement log:
  - "Today I reduced risk by..."

### 8) Communication Upgrade Script (Use Daily)

Replace "I learned" with this format:

1. **Context**: "Service X had risk/problem Y."
2. **Action**: "I implemented Z control/fix."
3. **Evidence**: "Scan/test/metric moved from A to B."
4. **Impact**: "This reduced risk/MTTR/cost by..."

Example:
"Auth service accepted invalid input and logged sensitive fields. I added schema validation and log redaction, then ran tests and Bandit. Failed cases now return 400 and secret leakage in logs is eliminated. This reduced injection and credential exposure risk."

---

## 🚀 Your Weapon: This Roadmap

This is not a tutorial. This is a **battle plan**.

Every check mark is proof you know something. Every destroy/fix drill makes you unshakeable. Every interview scenario you practice is one less surprise in real interviews.

By Week 6, you won't just know DevSecOps. **You will BE a senior-track DevSecOps engineer capable of building, securing, and operating production systems.**

Your target companies are looking for you.

Now go build. 💪🔐
