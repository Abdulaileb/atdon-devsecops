# Hands-On DevSecOps Practice Exercises

> **Goal**: Build muscle memory through repetitive, hands-on practice without AI assistance.

## 🛠️ Exercise Structure
- **Type commands manually** - No copy/paste
- **Document your learnings** in PROGRESS.md
- **Time yourself** - Track improvement over iterations
- **Break and fix** - Intentionally create errors, then troubleshoot

---

## Week 1-2: Linux & Shell Scripting

### Exercise 1: File System Operations (30 mins)
```bash
# Tasks:
1. Create directory structure: /opt/taskapp/{logs,config,data,backups,scripts}
2. Create 10 dummy log files with timestamps
3. Set permissions: 755 for dirs, 644 for files
4. Find all files larger than 1MB
5. Archive logs older than 7 days

# Success Criteria:
- Proper directory structure created
- Correct permissions applied
- Archive created with timestamp
```

### Exercise 2: System Monitoring Script (45 mins)
Write a bash script `monitor.sh` that:
```bash
#!/bin/bash
# Requirements:
- Check disk usage (alert if > 80%)
- Check CPU usage
- Check memory usage
- Log results to file with timestamp
- Send email if threshold exceeded
- Run every 5 minutes via cron
```

### Exercise 3: Log Analysis (30 mins)
```bash
# Given application logs in logs/app.log:
1. Count number of ERROR entries
2. Extract all 500 status codes
3. Find top 10 most accessed endpoints
4. Calculate average response time
5. Group errors by hour of day

# Use: grep, awk, sed, sort, uniq
```

### Exercise 4: Process Management (20 mins)
```bash
# Tasks:
1. Find Python processes and their PIDs
2. Check resource usage (CPU, Memory)
3. Kill processes gracefully (SIGTERM)
4. Kill unresponsive process (SIGKILL)
5. Start process in background
6. Bring to foreground
```

### Exercise 5: Backup Script (60 mins)
Create `backup.sh` with:
```bash
# Features:
- Backup application files
- Include timestamp in filename
- Compress with tar.gz
- Keep only last 7 backups
- Calculate backup size
- Log backup status
- Error handling
- Email notification

# Test: Run multiple times, verify rotation
```

---

## Week 3-4: Git Mastery

### Exercise 6: Git Workflow Practice (45 mins)
```bash
# Scenario: Feature development workflow
1. Clone repository
2. Create feature branch: feature/user-authentication
3. Make 5 commits with meaningful messages
4. Push to remote
5. Create pull request
6. Simulate code review changes
7. Squash commits to 1
8. Merge to develop
9. Delete feature branch

# Repeat 10 times to build muscle memory
```

### Exercise 7: Git Conflict Resolution (30 mins)
```bash
# Setup:
1. Create two branches from main
2. Edit same file in both branches
3. Merge first branch
4. Attempt to merge second (conflict!)

# Resolve:
- Manually fix conflicts
- Test application still works
- Complete merge
- Push to remote

# Practice: 5 different conflict scenarios
```

### Exercise 8: Git History Manipulation (45 mins)
```bash
# Tasks:
1. Rewrite last 5 commits with interactive rebase
2. Squash 3 commits into 1
3. Edit commit message from 3 commits ago
4. Reorder commits
5. Drop unwanted commit
6. Cherry-pick commit from another branch
7. Use git reflog to recover "lost" commit
```

### Exercise 9: Git Bisect for Bug Hunting (30 mins)
```bash
# Scenario: Bug introduced in last 20 commits
1. Start git bisect
2. Mark good and bad commits
3. Test each commit
4. Find exact commit that introduced bug
5. Revert that commit
6. Create hotfix branch
```

---

## Week 5-6: Docker Deep Dive

### Exercise 10: Containerize Task API (60 mins)
```bash
# Without looking at existing Dockerfile:
1. Write Dockerfile from scratch
2. Use multi-stage build
3. Optimize image size (< 200MB)
4. Add health check
5. Run as non-root user
6. Build image
7. Run container
8. Test API endpoints
9. Check logs
10. Execute into container

# Compare: Your image size vs official images
```

### Exercise 11: Docker Networking (45 mins)
```bash
# Tasks:
1. Create custom bridge network
2. Run API container in network
3. Run PostgreSQL in same network
4. Verify containers can communicate
5. Expose API to host
6. Test from host machine
7. Inspect network
8. Add Redis to network
9. Configure API to use Redis

# Test: Restart containers, verify connectivity
```

### Exercise 12: Docker Volumes (30 mins)
```bash
# Persistent Data:
1. Create named volume for PostgreSQL data
2. Run database with volume
3. Insert test data
4. Stop container
5. Remove container
6. Start new container with same volume
7. Verify data persists

# Test: Delete container, data remains
```

### Exercise 13: Docker Compose Stack (60 mins)
```bash
# Without looking at existing docker-compose.yml:
1. Write docker-compose.yml from scratch
2. Define services: app, db, redis, prometheus, grafana
3. Configure networks
4. Configure volumes
5. Set environment variables
6. Add health checks
7. Set resource limits
8. Add depends_on for startup order
9. Start stack
10. Verify all services running

# Test: docker-compose up/down 5 times
```

### Exercise 14: Docker Debugging (45 mins)
```bash
# Scenarios to debug:
1. Container exits immediately (check logs)
2. Cannot connect to database (network issue)
3. Out of disk space (clean up)
4. Port already in use (find & kill)
5. Permission denied (user/volume issues)

# Practice: Intentionally break, then fix
```

---

## Week 7-8: CI/CD Pipeline

### Exercise 15: GitHub Actions Pipeline (90 mins)
```bash
# Build from scratch:
1. Create .github/workflows/ci.yml
2. Add trigger conditions (push, PR)
3. Set up Python environment
4. Install dependencies with caching
5. Run linter (ruff)
6. Run tests with coverage
7. Build Docker image
8. Push to container registry
9. Add status badges to README

# Test: Make PR, watch pipeline run
```

### Exercise 16: Multi-Stage Pipeline (60 mins)
```bash
# Create separate jobs:
1. Lint job
2. Security scan job (runs in parallel)
3. Test job (depends on lint)
4. Build job (depends on test)
5. Deploy job (depends on build, manual approval)

# Add: Artifacts upload/download between jobs
```

### Exercise 17: Pipeline Optimization (45 mins)
```bash
# Optimize for speed:
1. Cache pip dependencies
2. Cache Docker layers
3. Run jobs in parallel where possible
4. Use matrix strategy for multiple Python versions
5. Measure: Before vs After execution time

# Goal: Reduce pipeline time by 50%
```

### Exercise 18: Deployment Strategies (60 mins)
```bash
# Implement:
1. Blue-Green Deployment
   - Deploy to "green" environment
   - Run smoke tests
   - Switch traffic
   - Keep "blue" for rollback

2. Canary Deployment
   - Deploy to 10% of servers
   - Monitor error rate
   - Gradually increase to 100%
   - Rollback if errors spike
```

---

## Week 9-10: Kubernetes Hands-On

### Exercise 19: K8s Cluster Setup (60 mins)
```bash
# Local Kubernetes:
1. Install minikube or kind
2. Start cluster
3. Verify nodes
4. Install kubectl
5. Configure kubectl context
6. Deploy dashboard
7. Access dashboard

# Practice: Delete cluster, recreate from scratch
```

### Exercise 20: Deploy Task API to K8s (90 mins)
```bash
# Without looking at existing manifests:
1. Write deployment.yaml from scratch
2. Define: namespace, deployment, service, ingress
3. Set resource requests/limits
4. Add liveness/readiness probes
5. Configure ConfigMap for env vars
6. Create Secret for database password
7. Apply manifests
8. Verify pods running
9. Test API through service
10. Check logs

# Test: Delete pod, watch auto-recreation
```

### Exercise 21: K8s Scaling (45 mins)
```bash
# Manual & Auto Scaling:
1. Scale deployment to 5 replicas
2. Watch pods being created
3. Create HPA (Horizontal Pod Autoscaler)
4. Generate load (with hey or ab)
5. Watch pods scale up
6. Remove load
7. Watch pods scale down

# Observe: Metrics, events, pod distribution
```

### Exercise 22: K8s Troubleshooting (60 mins)
```bash
# Debug these scenarios:
1. CrashLoopBackOff
   - Check logs
   - Check events
   - Describe pod
   - Fix issue

2. ImagePullBackOff
   - Check image name
   - Check registry auth
   - Fix and redeploy

3. Pod Pending
   - Check resource availability
   - Check node selector
   - Fix scheduling issue

4. Service not accessible
   - Check service selector
   - Check pod labels
   - Test with port-forward
   - Fix networking

# Practice: Break intentionally, fix systematically
```

### Exercise 23: K8s ConfigMaps & Secrets (30 mins)
```bash
# Tasks:
1. Create ConfigMap from file
2. Create ConfigMap from literal values
3. Mount ConfigMap as volume
4. Use ConfigMap as env vars
5. Create Secret for DB password
6. Mount Secret as volume
7. Update ConfigMap (rolling restart)
```

### Exercise 24: K8s Persistent Storage (45 mins)
```bash
# Persistent Volumes:
1. Create PersistentVolume (PV)
2. Create PersistentVolumeClaim (PVC)
3. Use PVC in deployment
4. Write data to volume
5. Delete pod
6. Verify data persists
7. Backup data from PV
```

---

## Week 11-12: Infrastructure as Code

### Exercise 25: Terraform AWS VPC (90 mins)
```bash
# Build from scratch:
1. Create main.tf
2. Define AWS provider
3. Create VPC (10.0.0.0/16)
4. Create 2 public subnets (different AZs)
5. Create 2 private subnets
6. Create Internet Gateway
7. Create NAT Gateway
8. Configure route tables
9. Add outputs (VPC ID, subnet IDs)

# Commands:
terraform init
terraform plan
terraform apply
terraform destroy

# Practice: 3 times without looking at docs
```

### Exercise 26: Terraform EC2 Auto Scaling (60 mins)
```bash
# Resources:
1. Launch template with user data
2. Auto Scaling Group (2-5 instances)
3. Target Group
4. Application Load Balancer
5. Security Groups (ALB, EC2)
6. CloudWatch alarms for scaling

# Test: Generate load, watch scaling
```

### Exercise 27: Terraform Modules (75 mins)
```bash
# Create reusable modules:
1. Module: vpc
   - Input: cidr, name
   - Output: vpc_id, subnet_ids

2. Module: application
   - Input: vpc_id, subnet_ids, app_name
   - Output: alb_dns, asg_name

3. Root module:
   - Use both modules
   - Deploy to dev environment
   - Deploy to prod environment

# Test: terraform workspace for env separation
```

### Exercise 28: Terraform State Management (45 mins)
```bash
# Tasks:
1. Configure S3 backend for state
2. Enable state locking with DynamoDB
3. Import existing resource
4. Move resource to different module
5. Remove resource from state
6. Taint resource for recreation

# Practice: State manipulation commands
```

---

## Week 13-14: Monitoring & Observability

### Exercise 29: Prometheus Setup (60 mins)
```bash
# From scratch:
1. Install Prometheus
2. Configure prometheus.yml
3. Add Task API as target
4. Add alerting rules
5. Query metrics in Prometheus UI
6. Create recording rules
7. Test alerts

# Queries to practice:
- Request rate
- Error rate
- Response time (p95, p99)
- Active connections
```

### Exercise 30: Grafana Dashboards (75 mins)
```bash
# Create dashboards:
1. System metrics (CPU, memory, disk, network)
2. Application metrics (requests, errors, latency)
3. Database metrics (connections, queries, locks)
4. Business metrics (tasks created, completed)

# Features:
- Variables for filtering
- Annotations for deployments
- Alerts on panels
- Dashboard links
```

### Exercise 31: Log Aggregation (90 mins)
```bash
# ELK Stack setup:
1. Deploy Elasticsearch
2. Deploy Logstash
3. Deploy Kibana
4. Configure Filebeat on app
5. Ship logs to Elasticsearch
6. Create index patterns in Kibana
7. Build searches and visualizations
8. Create dashboard

# Practice queries:
- All errors in last hour
- 500 errors by endpoint
- Slow queries (>1s)
```

### Exercise 32: Distributed Tracing (60 mins)
```bash
# Jaeger setup:
1. Deploy Jaeger
2. Instrument app with OpenTelemetry
3. Generate traces
4. View traces in Jaeger UI
5. Analyze service dependencies
6. Find performance bottlenecks

# Add: Trace context propagation
```

---

## Week 15-16: Security Practice

### Exercise 33: Container Security Hardening (60 mins)
```bash
# Harden Dockerfile:
1. Use minimal base image (distroless)
2. Multi-stage build to reduce size
3. Run as non-root user (UID 1000)
4. Remove unnecessary packages
5. Scan with Trivy
6. Fix vulnerabilities
7. Sign image
8. Verify signature

# Goal: Zero high/critical vulnerabilities
```

### Exercise 34: Secrets Management (45 mins)
```bash
# HashiCorp Vault:
1. Install Vault
2. Initialize and unseal
3. Enable KV secrets engine
4. Store database credentials
5. Create policy for app access
6. Configure app to read from Vault
7. Enable secrets rotation
8. Test rotation

# Alternative: AWS Secrets Manager
```

### Exercise 35: Security Scanning (60 mins)
```bash
# Implement in CI/CD:
1. SAST with Bandit
   - Scan code
   - Fix high severity issues
   - Add to pipeline

2. Dependency scan with Safety
   - Scan requirements.txt
   - Update vulnerable packages
   - Add to pipeline

3. Container scan with Trivy
   - Scan Docker image
   - Fix vulnerabilities
   - Add to pipeline

4. DAST with OWASP ZAP
   - Scan running application
   - Fix identified issues
```

### Exercise 36: K8s Security (45 mins)
```bash
# Implement:
1. NetworkPolicies (ingress/egress rules)
2. PodSecurityPolicies
3. RBAC (Roles, RoleBindings)
4. Secrets encryption at rest
5. Security contexts (non-root, read-only filesystem)
6. Resource quotas per namespace
7. OPA/Gatekeeper policies

# Test: Try to violate policies, verify blocked
```

---

## Week 17-18: Real-World Scenarios

### Exercise 37: Production Incident - Application Down (30 mins)
```bash
# Scenario: Users report app is down
# Your response:
1. Check monitoring dashboards
2. Check if pods are running
3. Check pod logs
4. Check recent deployments
5. Check resource utilization
6. Check database connectivity
7. Rollback if needed
8. Write postmortem

# Time yourself: How fast can you diagnose?
```

### Exercise 38: Production Incident - High Latency (45 mins)
```bash
# Scenario: API response time increased from 100ms to 2s
# Debug:
1. Check application metrics
2. Check database query performance
3. Check network latency
4. Check for N+1 queries
5. Check cache hit rate
6. Profile slow endpoints
7. Implement fix
8. Verify improvement

# Document: Root cause, fix, prevention
```

### Exercise 39: Production Incident - Memory Leak (60 mins)
```bash
# Scenario: Pods being OOMKilled
# Investigate:
1. Check memory usage over time
2. Get heap dump
3. Analyze with memory profiler
4. Identify leak source
5. Fix code
6. Deploy fix
7. Monitor memory usage
8. Adjust resource limits

# Practice: Intentionally create leak, find and fix
```

### Exercise 40: Disaster Recovery Drill (90 mins)
```bash
# Scenario: Complete environment loss
# Recover:
1. Restore infrastructure from Terraform
2. Restore database from backup
3. Deploy application
4. Restore configurations
5. Test functionality
6. Verify data integrity
7. Update DNS
8. Document RTO and RPO

# Time goal: < 2 hours to full recovery
```

---

## Week 19-20: End-to-End Projects

### Exercise 41: Zero-Downtime Deployment (120 mins)
```bash
# Implement:
1. Blue-Green deployment strategy
2. Health check endpoint
3. Database migration strategy
4. Traffic switching (load balancer)
5. Automated rollback on failure
6. Smoke tests
7. Monitoring during deployment

# Test: Deploy 10 times, zero downtime
```

### Exercise 42: Multi-Region Deployment (180 mins)
```bash
# Build:
1. Deploy to 3 AWS regions
2. Global load balancer (Route 53)
3. Database replication (primary-replica)
4. Cross-region failover
5. Latency-based routing
6. Monitoring per region

# Test: Simulate region failure
```

### Exercise 43: Complete CI/CD with GitOps (180 mins)
```bash
# Implement:
1. Git repository as source of truth
2. GitHub Actions for CI
3. ArgoCD for CD
4. Environment branches (dev, staging, prod)
5. Automated testing at each stage
6. Manual approval for prod
7. Automatic rollback on failure
8. Slack notifications

# Test: Complete workflow from code commit to production
```

### Exercise 44: Observability Stack (240 mins)
```bash
# Build complete stack:
1. Metrics: Prometheus + Grafana
2. Logs: ELK Stack
3. Traces: Jaeger
4. Alerts: AlertManager + PagerDuty
5. Dashboards for SLOs
6. On-call rotation
7. Runbooks for common issues

# Test: Trigger alerts, follow runbooks
```

---

## Progress Tracking Template

Create `PRACTICE-LOG.md`:
```markdown
# DevSecOps Practice Log

## Week 1-2: Linux & Shell
- [ ] Exercise 1: File System Operations
  - Attempt 1: 45 mins (struggled with permissions)
  - Attempt 2: 30 mins (improved)
  - Attempt 3: 20 mins (smooth)

- [ ] Exercise 2: Monitoring Script
  - Date: 2026-02-15
  - Time: 60 mins
  - Issues faced: Cron syntax
  - Learnings: Always test scripts before adding to cron
  - Next: Make script more robust with error handling

...
```

---

## Daily Practice Routine

**Morning (30 mins)**
- Pick one exercise from current week
- Read requirements (no looking at solutions)
- Plan approach

**Afternoon (2 hours)**
- Implement exercise
- Make mistakes, google errors, learn
- Document issues faced

**Evening (30 mins)**
- Review what worked/didn't work
- Update practice log
- Prepare tomorrow's exercise

---

## Mastery Checklist

You've mastered a skill when you can:
- [ ] Complete exercise without documentation
- [ ] Explain every command/decision
- [ ] Troubleshoot issues independently
- [ ] Teach it to someone else
- [ ] Complete in reasonable time
- [ ] Handle variations of the problem

---

**Remember**: Type, don't copy. Break, then fix. Repeat until automatic.
