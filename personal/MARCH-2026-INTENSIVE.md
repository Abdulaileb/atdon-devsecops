# March 2026 DevOps Intensive Training Plan

> **Mission**: Build unshakeable fluency in Networking, Docker, Python, Terraform, and AWS CI/CD through repetition and explanation mastery.  
> **Duration**: March 1–31, 2026 (31 Days)  
> **Win Condition**: Build, break, fix, and explain your full DevOps stack without AI assistance.

---

## 🎯 March Learning Lane (Focus Only)

**What You're Mastering**:
1. **Linux Networking** (OSI, TCP/IP, DNS, ports, VPC concepts)
2. **Docker + Networking** (Images, compose, bridge networks, debugging)
3. **Python for DevOps** (Scripts, tests, automation, health checks)
4. **Terraform** (Modules, state, remote backend, AWS infra)
5. **AWS CI/CD** (GitHub Actions, security scans, deployment)
6. **DevSecOps Practices** (Security scanning, secrets management, compliance, threat detection)

**What's Frozen Until April**:
- Jenkins, Ansible, Kubernetes deep dive, monitoring stacks, service mesh

**Single Project for March**:
- **Task Management API** (your existing project)
- Week 1: Understand + test locally
- Week 2: Dockerize + compose networking
- Week 3: Terraform AWS infrastructure
- Week 4: GitHub Actions CI/CD pipeline
- Week 5: Failure injection + recovery drills

---

## 📋 Non-Negotiable Rules

1. **First 30 minutes of every issue**: No AI, only logs/docs/checklist
2. **Study → Build → Explain** cycle every session
3. **Teach-back every day**: Record yourself explaining (5–10 mins)
4. **If you can do it but can't explain it**: Not mastered yet (score = 1)
5. **Daily scorecard update**: Track 4 metrics (commands, tasks, debug, explain)

---

## ⏰ Daily Schedule (Wake 6:00 AM)

### Morning Session (06:00–09:00)
- **06:00–06:20** (20 min): Review yesterday notes + today's single objective
- **06:20–07:20** (60 min): Deep study (official docs, handwritten notes)
- **07:20–09:00** (100 min): Lab Block #1 (build from memory, type commands)

### Midday Micro Review (12:30–13:00)
- **12:30–13:00** (30 min): Recall commands/concepts without looking at notes first

### Evening Session (18:30–20:30)
- **18:30–20:00** (90 min): Lab Block #2 (break/fix + troubleshooting scenarios)
- **20:00–20:20** (20 min): Teach-back out loud (What, Why, How, Failure, Recovery)
- **20:20–20:30** (10 min): Update daily scorecard below

**Total Daily Time**: ~4 hours

---

## 📊 Daily Scorecard (Copy Each Day)

Track these 4 metrics daily. Score: 0 = don't know, 1 = with help, 2 = solo + explain

```
Date: _________

Commands recalled from memory: ___ /20
Tasks completed without AI: ___ /5
Incidents debugged end-to-end: ___ /3
Teach-back clarity (self-score): ___ /5

Today's Mastery Level:
- [Topic]: 0 | 1 | 2
- [Topic]: 0 | 1 | 2

Blockers/Notes:
-
-
```

---

## � DevSecOps Skills Roadmap (Integrated Throughout March)

### What is DevSecOps?
DevSecOps = **Security integrated into every stage** of the DevOps lifecycle, not bolted on at the end.

**Core Philosophy**: "Shift Left Security"
- Security starts at code commit, not at deployment
- Automate security testing in CI/CD
- Every team member is responsible for security
- Fail fast on critical vulnerabilities

---

### DevSecOps Skills You're Building in March

#### **Week 1-2: Foundation Security**
- [ ] **Secure Coding Practices**: Input validation, SQL injection prevention (SQLAlchemy ORM)
- [ ] **Linux Security**: File permissions (chmod), user management, sudo practices, SSH hardening
- [ ] **Container Security Basics**: Non-root users in Dockerfile, minimal base images, no secrets in images
- [ ] **Python Security**: Environment variables for secrets, `secrets` module, secure random generation

#### **Week 3: Infrastructure Security**
- [ ] **AWS IAM**: Least privilege principle, roles vs users, policies, MFA
- [ ] **Network Security**: Security Groups (allow-list), NACLs, private subnets, bastion hosts
- [ ] **Encryption**: At rest (EBS, S3), in transit (TLS/SSL), KMS for key management
- [ ] **Infrastructure as Code Security**: No hardcoded secrets, state file encryption, backend access control

#### **Week 4: CI/CD Security**
- [ ] **SAST (Static Application Security Testing)**: Bandit for Python code analysis
- [ ] **SCA (Software Composition Analysis)**: Safety for dependency vulnerabilities
- [ ] **Container Scanning**: Trivy for Docker image vulnerabilities
- [ ] **Secrets Management**: GitHub Secrets, AWS Secrets Manager, never commit secrets
- [ ] **SBOM (Software Bill of Materials)**: Track dependencies for supply chain security

#### **Week 5+: Advanced Security**
- [ ] **Compliance as Code**: CIS benchmarks, automated compliance checks
- [ ] **Security Monitoring**: CloudTrail, GuardDuty, security logs analysis
- [ ] **Incident Response**: Security playbooks, breach response procedures
- [ ] **Vulnerability Management**: CVE tracking, patching workflows

---

### DevSecOps Tools by Category

**Code Security (SAST)**:
- **Bandit** (Python) - Scans for common security issues
- **SonarQube** - Multi-language security and quality analysis
- **Semgrep** - Lightweight static analysis
- **git-secrets** - Prevent committing secrets

**Dependency Scanning (SCA)**:
- **Safety** (Python) - Check for known vulnerabilities in dependencies
- **Snyk** - Multi-language vulnerability scanner + fix recommendations
- **OWASP Dependency-Check** - Identifies project dependencies with known CVEs
- **Dependabot** (GitHub) - Automated dependency updates

**Container Security**:
- **Trivy** - Comprehensive container vulnerability scanner (best for beginners)
- **Clair** - Static analysis of vulnerabilities in containers
- **Anchore** - Deep image inspection and policy enforcement
- **Docker Bench** - Security best practices checker for Docker

**Infrastructure Security**:
- **tfsec** - Terraform static analysis for security issues
- **Checkov** - Policy-as-code for infrastructure (Terraform, CloudFormation)
- **ScoutSuite** - Multi-cloud security auditing
- **Prowler** - AWS security best practices assessment

**Secrets Management**:
- **HashiCorp Vault** - Industry standard secrets management
- **AWS Secrets Manager** - Managed secrets for AWS
- **SOPS** (Secrets OPerationS) - Encrypted file management
- **git-crypt** - Transparent file encryption in git

**Runtime Security**:
- **Falco** - Kubernetes runtime security
- **Aqua Security** - Container runtime protection
- **Sysdig** - Container and Kubernetes security

**Compliance & Auditing**:
- **OpenSCAP** - Security compliance automation
- **InSpec** - Compliance as code
- **CloudCustodian** - Cloud governance as code

**Security Testing (DAST)**:
- **OWASP ZAP** - Web application security testing
- **Nikto** - Web server scanner
- **Burp Suite** - Web vulnerability scanner

---

### DevSecOps Best Practices (Memorize These)

#### 1. **Shift Left Security**
```
Traditional:  Code → Build → Test → Security → Deploy
DevSecOps:    Code+Security → Build+Security → Test+Security → Deploy+Monitor
```

#### 2. **Defense in Depth** (Multiple security layers)
```
Layer 1: Code Security (SAST, code review)
Layer 2: Dependency Security (SCA, known CVEs)
Layer 3: Container Security (image scanning, runtime protection)
Layer 4: Infrastructure Security (IAM, network policies, encryption)
Layer 5: Application Security (WAF, rate limiting, input validation)
Layer 6: Monitoring & Response (logging, alerts, incident response)
```

#### 3. **Principle of Least Privilege**
- IAM roles: Only permissions needed for the task
- File permissions: `chmod 600` for sensitive files, not `777`
- Container users: Never run as root
- Network access: Allow specific IPs/ports, not `0.0.0.0/0` for everything

#### 4. **Secrets Management Rules**
- ❌ NEVER commit secrets to git
- ❌ NEVER hardcode credentials in code
- ❌ NEVER log secrets (even accidentally)
- ✅ Use environment variables
- ✅ Use secrets management tools (Vault, AWS Secrets Manager)
- ✅ Rotate secrets regularly
- ✅ Encrypt secrets at rest

#### 5. **Security in CI/CD Pipeline**
```yaml
# Security Gates in Pipeline
1. Pre-commit hooks: git-secrets (prevent secret commits)
2. SAST stage: Bandit, SonarQube (code vulnerabilities)
3. SCA stage: Safety, Snyk (dependency vulnerabilities)
4. Container stage: Trivy (image vulnerabilities)
5. Infrastructure stage: tfsec, Checkov (IaC security)
6. Deployment gate: Manual approval for prod
7. Post-deployment: Monitor security logs
```

**Pipeline Security Rules**:
- Fail pipeline on HIGH/CRITICAL vulnerabilities
- Generate SARIF reports for GitHub Security tab
- Store scan results as artifacts
- Alert security team on failures

#### 6. **Container Security Best Practices**
```dockerfile
# ✅ Good Dockerfile
FROM python:3.11-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /app /app

# Create non-root user
RUN useradd -m -u 1000 appuser && \
    chown -R appuser:appuser /app

USER appuser  # ✅ Never run as root

HEALTHCHECK --interval=30s CMD curl -f http://localhost:5000/health || exit 1

CMD ["gunicorn", "app:app"]
```

**Container Security Checklist**:
- [ ] Use minimal base images (alpine, slim, distroless)
- [ ] Scan images with Trivy before pushing
- [ ] Run as non-root user
- [ ] No secrets in image layers
- [ ] Sign and verify images
- [ ] Use specific image tags, not `latest`
- [ ] Regularly update base images

#### 7. **AWS Security Best Practices**
- Enable MFA on all accounts (especially root)
- Use IAM roles, not access keys when possible
- Enable CloudTrail for audit logging
- Encrypt EBS volumes and S3 buckets
- Use VPC with private subnets for databases
- Security Groups: Allow only required ports
- Enable GuardDuty for threat detection
- Regular security audits with AWS Security Hub

#### 8. **Incident Response Workflow**
```
1. DETECT: Alert triggered (GuardDuty, CloudWatch, security scan)
2. IDENTIFY: What's the threat? Severity? Scope?
3. CONTAIN: Isolate affected systems, revoke credentials
4. ERADICATE: Remove threat, patch vulnerability
5. RECOVER: Restore services, verify security
6. DOCUMENT: Write postmortem, update runbooks
7. IMPROVE: Add monitoring, update policies
```

---

### DevSecOps Interview Questions (Practice These)

**Fundamentals**:
1. What is DevSecOps and how is it different from DevOps?
2. Explain "shift left security" with examples
3. What is the principle of least privilege?
4. How do you handle secrets in CI/CD pipelines?
5. Explain defense in depth strategy

**Tools & Practices**:
6. What's the difference between SAST and DAST?
7. How does container image scanning work? (Trivy, Clair)
8. When would you use HashiCorp Vault vs AWS Secrets Manager?
9. What security checks should every CI/CD pipeline have?
10. How do you secure a Docker container?

**Scenarios**:
11. A high-severity CVE is found in a production dependency. What do you do?
12. Someone commits AWS credentials to GitHub. Walk me through your response.
13. Security scan fails in CI/CD. How do you decide whether to override or fix?
14. Explain how you'd secure a 3-tier web application on AWS
15. How do you ensure compliance as code (CIS benchmarks, SOC2)?

**Advanced**:
16. Explain supply chain security and SBOM
17. How would you implement zero-trust architecture?
18. What's your approach to runtime container security?
19. How do you monitor for security incidents in production?
20. Explain security considerations in Kubernetes

---

### DevSecOps Certifications Path

**Entry Level** (after March):
- ✅ **AWS Certified Security – Specialty**
  - Focus: Cloud security on AWS
  - Prerequisites: Solutions Architect Associate recommended
  - Timeline: 2-3 months prep

**Intermediate**:
- **Certified Kubernetes Security Specialist (CKS)**
  - Focus: K8s security
  - Prerequisites: CKA required
  - Timeline: 1-2 months prep

- **CompTIA Security+**
  - Focus: General security concepts
  - Entry-level security cert
  - Timeline: 1-2 months prep

**Advanced**:
- **Certified Information Systems Security Professional (CISSP)**
  - Industry gold standard
  - Requires 5 years experience
  - Timeline: 6+ months prep

- **Offensive Security Certified Professional (OSCP)**
  - Penetration testing focus
  - Very hands-on
  - Timeline: 3-6 months prep

**Recommended Order**:
1. AWS Security Specialty (April-May 2026)
2. Security+ (for fundamentals)
3. CKS (after mastering Kubernetes)

---

### March DevSecOps Weekly Focus

**Week 1 (Current)**: 
- Linux security hardening
- Secure Python coding
- Input validation practices

**Week 2**: 
- Container security (non-root users, slim images)
- Docker security scanning
- Secrets in containers

**Week 3**: 
- IAM best practices
- Network security (SGs, NACLs)
- Terraform security scanning (tfsec)

**Week 4**: 
- Full security pipeline (Bandit, Safety, Trivy)
- Secrets management (GitHub Secrets, AWS Secrets Manager)
- SARIF reports and GitHub Security integration

**Week 5**: 
- Security incident simulation
- Vulnerability response workflow
- Compliance checking

---

### Daily Security Practice (Add to Your Routine)

**Security Habit #1**: Before committing code
```bash
# Check for secrets
git-secrets --scan

# Run security linter
bandit -r . -ll

# Check dependencies
safety check
```

**Security Habit #2**: Before pushing Docker images
```bash
# Scan image
docker run --rm -v /var/run/docker.sock:/var/run/docker.sock \
  aquasec/trivy image your-image:tag

# Check for root user
docker inspect your-image:tag | grep -i user
```

**Security Habit #3**: After provisioning infrastructure
```bash
# Scan Terraform
tfsec .

# Check AWS security
aws iam get-account-summary
```

**Security Habit #4**: Daily security review
- Check CloudTrail logs for suspicious activity
- Review security scan reports from CI/CD
- Update dependencies with security patches

---

### Security Resources

**Books**:
1. "Security Engineering" by Ross Anderson
2. "The DevSecOps Playbook" by Sean Mack
3. "Container Security" by Liz Rice
4. "AWS Security" by Dylan Shield

**Online**:
- OWASP Top 10 (https://owasp.org/www-project-top-ten/)
- CIS Benchmarks (https://www.cisecurity.org/cis-benchmarks)
- AWS Security Best Practices
- Docker Security Best Practices

**Labs**:
- TryHackMe (security challenges)
- HackTheBox (penetration testing)
- AWS Security Labs
- OWASP WebGoat (vulnerable app for learning)

---

## 🗓️ Week 1 (Mar 1–7): Linux + Networking + Python

**Goal**: Master process management, networking commands, and Python ops scripts.

**⚠️ DevSecOps Focus This Week**: Linux security hardening, secure Python practices

### Main Topics to Learn
- **Linux Processes**: `ps`, `top`, `htop`, `kill`, signals (SIGTERM/SIGKILL), background/foreground jobs, `systemctl`
- **Networking Fundamentals**: OSI model (focus layers 3–7), TCP/IP, DNS basics, ports (0–1023 well-known)
- **Network Commands**: `ip addr`, `ip route`, `ss`, `netstat`, `ping`, `traceroute`, `curl`, `dig`, `nslookup`, `nc` (netcat)
- **Python for Ops**: argparse, subprocess, requests, logging, environment variables, error handling, pytest basics

### Project: Task API Local Setup + Health Check Script

---

### Day 1 (Saturday, Mar 1)
**Focus**: Linux process management + Task API local setup

**06:00–06:20** Review
- [ ] Read today's objective: understand processes and get Task API running locally

**06:20–07:20** Study
- [ ] Read: Linux process lifecycle (fork, exec, signals)
- [ ] Handwrite notes: `ps aux` columns meaning (PID, %CPU, %MEM, STAT, COMMAND)
- [ ] Study: Process states (Running, Sleeping, Zombie, Stopped)

**07:20–09:00** Lab #1
- [ ] Install dependencies for Task API: `pip install -r requirements.txt`
- [ ] Start PostgreSQL: `docker-compose up -d db`
- [ ] Run app locally: `python app.py`
- [ ] Practice commands:
  - `ps aux | grep python` (find app process)
  - `top` (monitor in real-time)
  - `kill -15 <PID>` (graceful stop)
  - `kill -9 <PID>` (force stop)
- [ ] Experiment: Start app in background (`python app.py &`), bring to foreground (`fg`), stop (`Ctrl+Z`, `bg`)

**12:30–13:00** Micro Review
- [ ] Without looking: write down 10 process commands from memory
- [ ] Explain to yourself: What's the difference between `kill -15` and `kill -9`?

**18:30–20:00** Lab #2
- [ ] Test Task API endpoints with `curl`:
  - `curl http://localhost:5000/health`
  - `curl -X POST http://localhost:5000/tasks -H "Content-Type: application/json" -d '{"title":"Test task","status":"pending"}'`
  - `curl http://localhost:5000/tasks`
- [ ] Monitor app logs: `tail -f logs/app.log`
- [ ] Break it: Kill PostgreSQL (`docker stop rebecca-db-1`), observe error, restart, verify recovery

**20:00–20:20** Teach-Back
- [ ] Record yourself explaining: "How Linux processes work, common states, and how to find/kill a process"

**20:20–20:30** Scorecard
- [ ] Update daily scorecard above

---

### Day 2 (Sunday, Mar 2)
**Focus**: Linux networking basics + port inspection

**06:00–06:20** Review
- [ ] Review yesterday's notes on processes
- [ ] Today's objective: understand network interfaces, routing, and port listening

**06:20–07:20** Study
- [ ] Read: OSI model overview (focus on Transport layer 4, Application layer 7)
- [ ] Study: IP addressing basics, subnet masks, localhost (127.0.0.1 vs 0.0.0.0)
- [ ] Handwrite: TCP vs UDP differences

**07:20–09:00** Lab #1
- [ ] Run: `ip addr` (list network interfaces, note inet addresses)
- [ ] Run: `ip route` (see default gateway)
- [ ] Run: `ss -tlnp` (list listening TCP ports, identify app on port 5000)
- [ ] Run: `ss -tunap` (all network connections)
- [ ] Run: `netstat -an | grep 5000` (alternative, check if app is listening)
- [ ] Practice: `ping 8.8.8.8`, `ping google.com` (test connectivity)
- [ ] Practice: `traceroute 8.8.8.8` (see network hops)

**12:30–13:00** Micro Review
- [ ] Draw OSI model layers from memory
- [ ] Explain: "What does it mean when an app listens on 0.0.0.0:5000 vs 127.0.0.1:5000?"

**18:30–20:00** Lab #2
- [ ] Use `curl` with verbose: `curl -v http://localhost:5000/health`
- [ ] Use `nc` (netcat) to test port: `nc -zv localhost 5000`
- [ ] Test DNS: `dig google.com`, `nslookup google.com`
- [ ] Break it: Change app port to 8080 in code, verify with `ss -tlnp`, test with curl
- [ ] Restore to port 5000

**20:00–20:20** Teach-Back
- [ ] Explain: "How to check if a service is running and listening on a specific port"

**20:20–20:30** Scorecard
- [ ] Update scorecard

---

### Day 3 (Monday, Mar 3)
**Focus**: Python script for health checks

**06:00–06:20** Review
- [ ] Review networking commands from Day 2
- [ ] Objective: Write a Python health check script with tests

**06:20–07:20** Study
- [ ] Read: Python `requests` library docs
- [ ] Study: `argparse` for CLI arguments
- [ ] Study: pytest basics (assert, fixtures, mocking)

**07:20–09:00** Lab #1
- [ ] Create `scripts/health_check.py`:
  ```python
  #!/usr/bin/env python3
  import requests
  import sys
  import argparse

  def check_health(url):
      try:
          response = requests.get(f"{url}/health", timeout=5)
          if response.status_code == 200:
              print(f"✓ Service healthy: {url}")
              return 0
          else:
              print(f"✗ Service unhealthy: {response.status_code}")
              return 1
      except requests.exceptions.RequestException as e:
          print(f"✗ Connection failed: {e}")
          return 2

  if __name__ == "__main__":
      parser = argparse.ArgumentParser(description="Check service health")
      parser.add_argument("url", help="Service URL (e.g., http://localhost:5000)")
      args = parser.parse_args()
      sys.exit(check_health(args.url))
  ```
- [ ] Make executable: `chmod +x scripts/health_check.py`
- [ ] Test: `python scripts/health_check.py http://localhost:5000`

**12:30–13:00** Micro Review
- [ ] Write function signatures from memory for health check script

**18:30–20:00** Lab #2
- [ ] Create `tests/test_health_check.py`:
  ```python
  import pytest
  from unittest.mock import patch, Mock
  from scripts.health_check import check_health

  def test_health_check_success():
      with patch('requests.get') as mock_get:
          mock_get.return_value = Mock(status_code=200)
          assert check_health("http://test") == 0

  def test_health_check_failure():
      with patch('requests.get') as mock_get:
          mock_get.return_value = Mock(status_code=500)
          assert check_health("http://test") == 1
  ```
- [ ] Run tests: `pytest tests/test_health_check.py -v`
- [ ] Break it: Stop the app, run script, verify it returns error code 2

**20:00–20:20** Teach-Back
- [ ] Explain: "How the health check script works, including error handling and exit codes"

**20:20–20:30** Scorecard
- [ ] Update scorecard

---

### Day 4 (Tuesday, Mar 4)
**Focus**: DNS resolution + curl deep dive

**06:00–06:20** Review
- [ ] Review Python script from Day 3
- [ ] Objective: Master DNS and HTTP debugging with curl

**06:20–07:20** Study
- [ ] Read: DNS resolution process (client → resolver → root → TLD → authoritative)
- [ ] Study: HTTP methods (GET, POST, PUT, DELETE)
- [ ] Study: HTTP headers (Content-Type, Authorization, User-Agent)

**07:20–09:00** Lab #1
- [ ] DNS practice:
  - `dig google.com` (see A records)
  - `dig google.com +trace` (follow full resolution)
  - `dig google.com MX` (mail servers)
  - `nslookup google.com`
- [ ] Curl practice:
  - `curl -I http://localhost:5000/health` (headers only)
  - `curl -X POST http://localhost:5000/tasks -H "Content-Type: application/json" -d '{"title":"DNS test","status":"pending"}' -v`
  - `curl --resolve example.com:80:127.0.0.1 http://example.com` (force DNS)

**12:30–13:00** Micro Review
- [ ] Draw DNS resolution flow from memory
- [ ] List 10 curl flags you learned

**18:30–20:00** Lab #2
- [ ] Write `scripts/api_test.sh`:
  ```bash
  #!/bin/bash
  set -euo pipefail

  API_URL="${1:-http://localhost:5000}"

  echo "Testing $API_URL..."
  
  # Health check
  curl -f "$API_URL/health" || exit 1
  
  # Create task
  curl -X POST "$API_URL/tasks" \
    -H "Content-Type: application/json" \
    -d '{"title":"Automation test","status":"pending"}' \
    -s | grep -q "success" || exit 1
  
  echo "All tests passed!"
  ```
- [ ] Test script with app running
- [ ] Break it: Stop app, verify script exits with error

**20:00–20:20** Teach-Back
- [ ] Explain: "How DNS resolution works and how to debug HTTP requests with curl"

**20:20–20:30** Scorecard
- [ ] Update scorecard

---

### Day 5 (Wednesday, Mar 5)
**Focus**: Network troubleshooting scenarios

**06:00–06:20** Review
- [ ] Review all networking commands from Week 1
- [ ] Objective: Practice troubleshooting common network issues

**06:20–07:20** Study
- [ ] Read: Common network issues (connection refused, timeout, DNS failure, port blocked)
- [ ] Study: Troubleshooting checklist methodology

**07:20–09:00** Lab #1
- [ ] Create checklist for "Service unreachable":
  1. Is service process running? (`ps aux | grep <service>`)
  2. Is service listening on port? (`ss -tlnp | grep <port>`)
  3. Can I connect locally? (`curl localhost:<port>`)
  4. Is firewall blocking? (check rules)
  5. Is DNS resolving? (`dig <hostname>`)
  6. Check logs for errors
- [ ] Practice each step on your Task API

**12:30–13:00** Micro Review
- [ ] Write troubleshooting checklist from memory

**18:30–20:00** Lab #2 (Failure injection)
- [ ] Scenario 1: Stop DB, start app, observe error, check logs, restart DB
- [ ] Scenario 2: Change app port in code but not in curl command, debug why connection fails
- [ ] Scenario 3: Block port with firewall rule (if possible), test connectivity, unblock
- [ ] Document each failure and recovery step

**20:00–20:20** Teach-Back
- [ ] Explain: "My systematic approach to debugging network connectivity issues"

**20:20–20:30** Scorecard
- [ ] Update scorecard

---

### Day 6 (Thursday, Mar 6)
**Focus**: Python log parser script + security log analysis

**🔐 DevSecOps Practice**: Detect security events in logs

**06:00–06:20** Review
- [ ] Review troubleshooting scenarios from Day 5
- [ ] Objective: Write a log parser to extract errors and security events

**06:20–07:20** Study
- [ ] Read: Regular expressions basics
- [ ] Study: Python `re` module
- [ ] Study: File I/O in Python
- [ ] **Security focus**: Common security log patterns (failed auth, SQL injection attempts, suspicious IPs)

**07:20–09:00** Lab #1
- [ ] Create `scripts/log_parser.py`:
  ```python
  #!/usr/bin/env python3
  import re
  import argparse
  from datetime import datetime
  from collections import Counter

  def parse_log(log_file, pattern="ERROR"):
      matches = []
      with open(log_file, 'r') as f:
          for line_num, line in enumerate(f, 1):
              if re.search(pattern, line, re.IGNORECASE):
                  matches.append((line_num, line.strip()))
      return matches

  def detect_security_events(log_file):
      """Detect common security patterns in logs"""
      security_patterns = {
          'failed_auth': r'(authentication failed|login failed|invalid credentials)',
          'sql_injection': r'(union select|drop table|; delete|; drop)',
          'xss_attempt': r'(<script|javascript:|onerror=)',
          'brute_force': r'(429|too many requests|rate limit)',
          'unauthorized': r'(401|403|unauthorized|forbidden)'
      }
      
      findings = {key: [] for key in security_patterns}
      
      with open(log_file, 'r') as f:
          for line_num, line in enumerate(f, 1):
              for event_type, pattern in security_patterns.items():
                  if re.search(pattern, line, re.IGNORECASE):
                      findings[event_type].append((line_num, line.strip()))
      
      return findings

  if __name__ == "__main__":
      parser = argparse.ArgumentParser(description="Parse logs for errors and security events")
      parser.add_argument("log_file", help="Path to log file")
      parser.add_argument("--pattern", help="Custom pattern to search")
      parser.add_argument("--security", action="store_true", help="Run security event detection")
      args = parser.parse_args()
      
      if args.security:
          print("🔐 Security Event Analysis")
          print("=" * 50)
          findings = detect_security_events(args.log_file)
          for event_type, events in findings.items():
              if events:
                  print(f"\n⚠️  {event_type.upper()}: {len(events)} occurrences")
                  for line_num, line in events[:5]:  # Show first 5
                      print(f"  Line {line_num}: {line[:80]}...")
      else:
          pattern = args.pattern or "ERROR"
          matches = parse_log(args.log_file, pattern)
          print(f"Found {len(matches)} matches for '{pattern}':")
          for line_num, line in matches[:20]:  # Show first 20
              print(f"Line {line_num}: {line}")
  ```
- [ ] Test on `logs/app.log`
- [ ] Create test log with security events to practice detection

**12:30–13:00** Micro Review
- [ ] Explain to yourself how the log parser works

**18:30–20:00** Lab #2
- [ ] Add unit tests for log parser
- [ ] Enhance: Add date filtering, output to JSON
- [ ] Test with different patterns (WARNING, INFO)

**20:00–20:20** Teach-Back
- [ ] Explain: "How to parse logs programmatically and why it's useful for DevOps"

**20:20–20:30** Scorecard
- [ ] Update scorecard

---

### Day 7 (Friday, Mar 7)
**Focus**: Week 1 review + timed troubleshooting challenge + security hardening

**🔐 DevSecOps Milestone**: Security awareness in Linux operations

**06:00–06:20** Review
- [ ] Review all Week 1 notes

**06:20–07:20** Study
- [ ] Review all commands learned this week
- [ ] Review Python scripts written
- [ ] **Security review**: File permissions, user privileges, secure Python practices

**07:20–09:00** Lab #1 (Timed challenges - no AI)
- [ ] Challenge 1 (15 min): Find and kill a specific process by name
- [ ] Challenge 2 (15 min): Check if port 5000 is open and identify what's using it
- [ ] Challenge 3 (30 min): Write a Python script that pings a list of hosts and reports status
- [ ] Challenge 4 (30 min): Debug a "connection refused" error (simulate by stopping app)
- [ ] **Security Challenge (30 min)**: Set up SSH key authentication, disable password auth, configure firewall rules

**12:30–13:00** Micro Review
- [ ] Self-quiz: 20 networking commands from memory
- [ ] Security self-quiz: Best practices for file permissions, secrets handling

**18:30–20:00** Lab #2
- [ ] Interview prep: Practice explaining Week 1 topics out loud
  - "How do you find what process is using a specific port?"
  - "Explain the difference between TCP and UDP"
  - "How would you troubleshoot an app that won't respond?"
  - **Security**: "How do you secure SSH access?" "What file permissions should sensitive files have?"
- [ ] Update personal troubleshooting runbook
- [ ] **Security audit**: Review all Python scripts for hardcoded secrets, fix if found

**20:00–20:20** Teach-Back
- [ ] Record 10-minute presentation: "Linux Networking Fundamentals for DevOps"
- [ ] Record 5-minute security segment: "Linux Security Hardening Basics"

**20:20–20:30** Scorecard
- [ ] Update scorecard
- [ ] Calculate week mastery score (average of daily scores)

**Week 1 Mastery Check**:
- [ ] Can explain: OSI model, TCP/IP, DNS, ports, process management
- [ ] Can execute: All networking commands without looking them up
- [ ] Can troubleshoot: Connection failures using systematic checklist
- [ ] Can write: Python scripts for health checks and log parsing
- [ ] **Security**: Understand file permissions, secure Python practices, no hardcoded secrets

---

## 🗓️ Week 2 (Mar 8–14): Docker + Docker Networking

**Goal**: Master Docker lifecycle, networking modes, and debugging container issues.

**🔐 DevSecOps Focus This Week**: Container security, non-root users, image scanning, minimal images

### Main Topics to Learn
- **Docker Fundamentals**: Images vs containers, layers, registry, tags, image optimization
- **Dockerfile**: Best practices, multi-stage builds, COPY vs ADD, USER, ENTRYPOINT vs CMD
- **Container Security**: Non-root users, minimal base images, no secrets in images, image signing
- **Docker Networking**: Bridge (default), custom networks, host, none, container-to-container communication
- **Docker Compose**: Services, networks, volumes, depends_on, health checks, environment variables
- **Debugging**: logs, exec, inspect, restart policies, exit codes, crash loops

### Project: Containerize Task API + Multi-container Setup

---

### Day 8 (Saturday, Mar 8)
**Focus**: Docker basics + containerize Task API

**06:00–06:20** Review
- [ ] Review Week 1 highlights
- [ ] Objective: Understand Docker architecture and build first image

**06:20–07:20** Study
- [ ] Read: Docker architecture (daemon, client, images, containers, registry)
- [ ] Study: Image layers and caching
- [ ] Handwrite: Dockerfile instructions (FROM, WORKDIR, COPY, RUN, CMD, EXPOSE)

**07:20–09:00** Lab #1
- [ ] Analyze existing `Dockerfile` in project
- [ ] Build image: `docker build -t task-api:v1 .`
- [ ] List images: `docker images`
- [ ] Inspect image: `docker inspect task-api:v1`
- [ ] Check image layers: `docker history task-api:v1`
- [ ] Run container: `docker run -d -p 5000:5000 --name task-api task-api:v1`
- [ ] Verify: `curl http://localhost:5000/health`

**12:30–13:00** Micro Review
- [ ] Draw Docker architecture diagram from memory

**18:30–20:00** Lab #2
- [ ] Practice commands:
  - `docker ps` (running containers)
  - `docker ps -a` (all containers)
  - `docker logs task-api` (view logs)
  - `docker logs -f task-api` (follow logs)
  - `docker exec -it task-api bash` (shell into container)
  - `docker stop task-api` (stop)
  - `docker start task-api` (start)
  - `docker rm task-api` (remove)
- [ ] Build → Run → Stop → Remove cycle 3 times

**20:00–20:20** Teach-Back
- [ ] Explain: "How Docker images and containers work, including the layered filesystem"

**20:20–20:30** Scorecard
- [ ] Update scorecard

---

### Day 9 (Sunday, Mar 9)
**Focus**: Dockerfile optimization + multi-stage builds

**06:00–06:20** Review
- [ ] Review Docker commands from Day 8
- [ ] Objective: Optimize Dockerfile for smaller image size

**06:20–07:20** Study
- [ ] Read: Multi-stage builds concept
- [ ] Study: Base image choices (alpine, slim, distroless)
- [ ] Study: Layer caching optimization

**07:20–09:00** Lab #1
- [ ] Check current image size: `docker images task-api:v1`
- [ ] Experiment with base images:
  - Build with `python:3.11` (default)
  - Build with `python:3.11-slim`
  - Build with `python:3.11-alpine`
- [ ] Compare sizes and document differences
- [ ] Optimize Dockerfile:
  - Order COPY commands (requirements.txt before code)
  - Use `--no-cache-dir` for pip
  - Minimize layers by combining RUN commands

**12:30–13:00** Micro Review
- [ ] List 5 Dockerfile best practices from memory

**18:30–20:00** Lab #2
- [ ] Create optimized Dockerfile with multi-stage build (if applicable)
- [ ] Add non-root user:
  ```dockerfile
  RUN useradd -m -u 1000 appuser
  USER appuser
  ```
- [ ] Add health check:
  ```dockerfile
  HEALTHCHECK --interval=30s --timeout=3s \
    CMD curl -f http://localhost:5000/health || exit 1
  ```
- [ ] Rebuild and test: `docker build -t task-api:v2 .`
- [ ] Compare v1 vs v2 image sizes

**20:00–20:20** Teach-Back
- [ ] Explain: "Dockerfile best practices and how multi-stage builds reduce image size"

**20:20–20:30** Scorecard
- [ ] Update scorecard

---

### Day 10 (Monday, Mar 10)
**Focus**: Docker networking deep dive

**06:00–06:20** Review
- [ ] Review Dockerfile optimizations from Day 9
- [ ] Objective: Master Docker network modes

**06:20–07:20** Study
- [ ] Read: Docker networking modes (bridge, host, none, custom)
- [ ] Study: Container name resolution and DNS
- [ ] Study: Port mapping (-p vs -P)

**07:20–09:00** Lab #1
- [ ] List networks: `docker network ls`
- [ ] Inspect bridge network: `docker network inspect bridge`
- [ ] Create custom network: `docker network create task-net`
- [ ] Run container on custom network: `docker run -d --name task-api --network task-net task-api:v2`
- [ ] Run another container and test connectivity:
  ```bash
  docker run --rm --network task-net alpine ping task-api
  ```
- [ ] Test name resolution:
  ```bash
  docker run --rm --network task-net alpine nslookup task-api
  ```

**12:30–13:00** Micro Review
- [ ] Draw diagram showing bridge vs custom network

**18:30–20:00** Lab #2
- [ ] Experiment with network modes:
  - Run with `--network host` (shares host network)
  - Run with `--network none` (no network)
- [ ] Test container-to-container communication on custom network
- [ ] Port mapping practice:
  - `-p 8080:5000` (map host 8080 to container 5000)
  - `-p 127.0.0.1:8080:5000` (bind to localhost only)
- [ ] Inspect network: `docker network inspect task-net`

**20:00–20:20** Teach-Back
- [ ] Explain: "Docker networking modes and when to use each"

**20:20–20:30** Scorecard
- [ ] Update scorecard

---

### Day 11 (Tuesday, Mar 11)
**Focus**: Docker Compose + multi-container setup

**06:00–06:20** Review
- [ ] Review Docker networking from Day 10
- [ ] Objective: Master Docker Compose for multi-container apps

**06:20–07:20** Study
- [ ] Read: Docker Compose concepts (services, networks, volumes)
- [ ] Study: Compose file structure (version, services, networks, volumes)
- [ ] Study: depends_on and healthchecks

**07:20–09:00** Lab #1
- [ ] Analyze `docker-compose.yml` in project
- [ ] Start stack: `docker-compose up -d`
- [ ] Check status: `docker-compose ps`
- [ ] View logs: `docker-compose logs -f app`
- [ ] Test connectivity between app and db containers
- [ ] Stop stack: `docker-compose down`

**12:30–13:00** Micro Review
- [ ] Write docker-compose.yml structure from memory

**18:30–20:00** Lab #2
- [ ] Enhance `docker-compose.yml`:
  - Add custom network
  - Add health checks for all services
  - Add restart policies
  - Add environment variables file (.env)
- [ ] Test: `docker-compose config` (validate syntax)
- [ ] Practice:
  - `docker-compose up -d --build` (rebuild images)
  - `docker-compose restart app` (restart one service)
  - `docker-compose exec app bash` (shell into service)

**20:00–20:20** Teach-Back
- [ ] Explain: "How Docker Compose orchestrates multi-container applications"

**20:20–20:30** Scorecard
- [ ] Update scorecard

---

### Day 12 (Wednesday, Mar 12)
**Focus**: Docker debugging + troubleshooting crash loops

**06:00–06:20** Review
- [ ] Review Docker Compose from Day 11
- [ ] Objective: Master debugging techniques for container issues

**06:20–07:20** Study
- [ ] Read: Common container issues (CrashLoopBackOff, exit codes, OOM killed)
- [ ] Study: Docker logs vs docker inspect vs docker events
- [ ] Study: Health checks and restart policies

**07:20–09:00** Lab #1
- [ ] Debugging practice:
  - `docker logs <container>` (view logs)
  - `docker logs --tail 50 <container>` (last 50 lines)
  - `docker logs --since 10m <container>` (last 10 minutes)
  - `docker inspect <container>` (full details)
  - `docker inspect <container> | grep -i status` (check status)
  - `docker stats` (resource usage)
  - `docker events` (real-time events)
- [ ] Check exit codes: `docker inspect <container> --format='{{.State.ExitCode}}'`

**12:30–13:00** Micro Review
- [ ] Create troubleshooting checklist for container issues

**18:30–20:00** Lab #2 (Failure injection)
- [ ] Scenario 1: Break Dockerfile (bad CMD), build, run, debug, fix
- [ ] Scenario 2: Remove DATABASE_URL env var, observe crash, check logs, fix
- [ ] Scenario 3: Set memory limit too low, observe OOM kill, increase limit
- [ ] Scenario 4: Wrong port mapping, test connectivity, fix
- [ ] Document each failure, symptoms, debugging steps, and resolution

**20:00–20:20** Teach-Back
- [ ] Explain: "How to systematically debug a container that won't start or keeps crashing"

**20:20–20:30** Scorecard
- [ ] Update scorecard

---

### Day 13 (Thursday, Mar 13)
**Focus**: Docker volumes + data persistence

**06:00–06:20** Review
- [ ] Review debugging techniques from Day 12
- [ ] Objective: Understand Docker volumes for persistent data

**06:20–07:20** Study
- [ ] Read: Docker storage (volumes, bind mounts, tmpfs)
- [ ] Study: Volume lifecycle and management
- [ ] Study: When to use volumes vs bind mounts

**07:20–09:00** Lab #1
- [ ] Volume basics:
  - `docker volume create pgdata` (create volume)
  - `docker volume ls` (list volumes)
  - `docker volume inspect pgdata` (details)
- [ ] Run PostgreSQL with volume:
  ```bash
  docker run -d --name postgres \
    -e POSTGRES_PASSWORD=secret \
    -v pgdata:/var/lib/postgresql/data \
    postgres:15
  ```
- [ ] Verify data persists:
  - Stop and remove container
  - Run new container with same volume
  - Verify data is still there

**12:30–13:00** Micro Review
- [ ] Explain difference between volumes and bind mounts

**18:30–20:00** Lab #2
- [ ] Update `docker-compose.yml` to use named volumes for database
- [ ] Bind mount practice:
  - Mount code directory for live reload
  - Mount logs directory to host
- [ ] Test data persistence across compose down/up cycles
- [ ] Cleanup: `docker volume prune`

**20:00–20:20** Teach-Back
- [ ] Explain: "Docker storage options and when to use volumes vs bind mounts"

**20:20–20:30** Scorecard
- [ ] Update scorecard

---

### Day 14 (Friday, Mar 14)
**Focus**: Week 2 review + Docker proficiency test

**06:00–06:20** Review
- [ ] Review all Docker concepts from Week 2

**06:20–07:20** Study
- [ ] Review all Docker commands learned
- [ ] Review Dockerfile syntax
- [ ] Review docker-compose.yml structure

**07:20–09:00** Lab #1 (Timed challenges - no AI)
- [ ] Challenge 1 (20 min): Build optimized Docker image from scratch
- [ ] Challenge 2 (20 min): Debug a container that exits immediately
- [ ] Challenge 3 (30 min): Create docker-compose.yml for app + db + redis with custom network
- [ ] Challenge 4 (30 min): Troubleshoot networking issue between containers

**12:30–13:00** Micro Review
- [ ] Self-quiz: 30 Docker commands from memory

**18:30–20:00** Lab #2
- [ ] Interview prep:
  - "What's the difference between COPY and ADD?"
  - "Explain multi-stage builds and their benefits"
  - "How does Docker networking work?"
  - "How do you debug a container that keeps restarting?"
- [ ] Build complete Docker stack from memory (no looking at files)
- [ ] Update personal Docker troubleshooting runbook

**20:00–20:20** Teach-Back
- [ ] Record 10-minute presentation: "Docker Fundamentals and Networking for DevOps"

**20:20–20:30** Scorecard
- [ ] Update scorecard
- [ ] Calculate Week 2 mastery score

**Week 2 Mastery Check**:
- [ ] Can build: Optimized Docker images following best practices
- [ ] Can explain: Image layers, networking modes, volumes
- [ ] Can debug: Container crashes, networking issues, restart loops
- [ ] Can orchestrate: Multi-container apps with Docker Compose

---

## 🗓️ Week 3 (Mar 15–21): Terraform + AWS Infrastructure

**Goal**: Master Terraform workflow, modules, remote state, and provision AWS infrastructure.

**🔐 DevSecOps Focus This Week**: IAM least privilege, network security, infrastructure scanning, secrets management

### Main Topics to Learn
- **Terraform Fundamentals**: HCL syntax, resources, data sources, variables, outputs, locals
- **Terraform Lifecycle**: init → plan → apply → destroy, state management, drift detection
- **Modules**: Structure, inputs, outputs, versioning, when to use
- **Remote State**: S3 backend (encrypted), state locking with DynamoDB, team collaboration
- **AWS Resources**: VPC, subnets, security groups, EC2, IAM roles, S3, RDS basics
- **Best Practices**: Workspaces, naming conventions, tagging, sensitive data handling
- **Infrastructure Security**: tfsec scanning, no hardcoded secrets, encryption at rest/transit

### Project: Terraform AWS Infrastructure for Task API

---

### Day 15 (Saturday, Mar 15)
**Focus**: Terraform basics + first resource

**06:00–06:20** Review
- [ ] Review Week 2 Docker highlights
- [ ] Objective: Understand Terraform workflow and create first AWS resource

**06:20–07:20** Study
- [ ] Read: Terraform architecture (providers, resources, state)
- [ ] Study: HCL syntax basics
- [ ] Study: AWS provider configuration
- [ ] Handwrite: terraform command lifecycle

**07:20–09:00** Lab #1
- [ ] Install Terraform (if needed): `choco install terraform` (Windows)
- [ ] Create `terraform/` directory
- [ ] Create `main.tf`:
  ```hcl
  terraform {
    required_providers {
      aws = {
        source  = "hashicorp/aws"
        version = "~> 5.0"
      }
    }
  }

  provider "aws" {
    region = "us-east-1"
  }

  resource "aws_s3_bucket" "terraform_demo" {
    bucket = "my-terraform-demo-${random_id.suffix.hex}"
    
    tags = {
      Name        = "TerraformDemo"
      Environment = "learning"
      ManagedBy   = "terraform"
    }
  }

  resource "random_id" "suffix" {
    byte_length = 4
  }

  output "bucket_name" {
    value = aws_s3_bucket.terraform_demo.id
  }
  ```
- [ ] Run: `terraform init`
- [ ] Run: `terraform fmt` (format code)
- [ ] Run: `terraform validate` (validate syntax)
- [ ] Run: `terraform plan` (preview changes)
- [ ] Run: `terraform apply` (create resources)
- [ ] Verify S3 bucket in AWS Console

**12:30–13:00** Micro Review
- [ ] Draw Terraform workflow diagram from memory

**18:30–20:00** Lab #2
- [ ] Inspect state: `terraform show`
- [ ] List state resources: `terraform state list`
- [ ] Show specific resource: `terraform state show aws_s3_bucket.terraform_demo`
- [ ] Modify bucket tags in code
- [ ] Run `terraform plan` (see diff)
- [ ] Apply changes: `terraform apply`
- [ ] Destroy: `terraform destroy`
- [ ] Practice full lifecycle 2 more times

**20:00–20:20** Teach-Back
- [ ] Explain: "Terraform workflow and how state tracking works"

**20:20–20:30** Scorecard
- [ ] Update scorecard

---

### Day 16 (Sunday, Mar 16)
**Focus**: Variables, outputs, and locals

**06:00–06:20** Review
- [ ] Review Terraform basics from Day 15
- [ ] Objective: Master Terraform variable system

**06:20–07:20** Study
- [ ] Read: Input variables (types, defaults, validation)
- [ ] Study: Output values
- [ ] Study: Local values

**07:20–09:00** Lab #1
- [ ] Create `variables.tf`:
  ```hcl
  variable "environment" {
    description = "Environment name"
    type        = string
    default     = "dev"
    
    validation {
      condition     = contains(["dev", "staging", "prod"], var.environment)
      error_message = "Environment must be dev, staging, or prod."
    }
  }

  variable "aws_region" {
    description = "AWS region"
    type        = string
    default     = "us-east-1"
  }

  variable "instance_type" {
    description = "EC2 instance type"
    type        = string
    default     = "t3.micro"
  }

  variable "tags" {
    description = "Common tags"
    type        = map(string)
    default     = {}
  }
  ```
- [ ] Create `outputs.tf`:
  ```hcl
  output "environment" {
    description = "Current environment"
    value       = var.environment
  }

  output "region" {
    description = "AWS region"
    value       = var.aws_region
  }
  ```
- [ ] Create `locals.tf`:
  ```hcl
  locals {
    common_tags = merge(
      var.tags,
      {
        Environment = var.environment
        ManagedBy   = "terraform"
        Project     = "task-api"
      }
    )
    
    name_prefix = "task-api-${var.environment}"
  }
  ```

**12:30–13:00** Micro Review
- [ ] Explain difference between variables, locals, and outputs

**18:30–20:00** Lab #2
- [ ] Update `main.tf` to use variables and locals
- [ ] Create `terraform.tfvars`:
  ```hcl
  environment = "dev"
  aws_region  = "us-east-1"
  tags = {
    Owner = "YourName"
    Team  = "DevOps"
  }
  ```
- [ ] Test: `terraform plan -var="environment=staging"`
- [ ] Apply with different variable values
- [ ] Practice: pass variables via CLI, tfvars file, and environment variables

**20:00–20:20** Teach-Back
- [ ] Explain: "How Terraform variables work and variable precedence rules"

**20:20–20:30** Scorecard
- [ ] Update scorecard

---

### Day 17 (Monday, Mar 17)
**Focus**: Terraform modules

**06:00–06:20** Review
- [ ] Review variables from Day 16
- [ ] Objective: Create reusable Terraform modules

**06:20–07:20** Study
- [ ] Read: Module structure and best practices
- [ ] Study: Module inputs and outputs
- [ ] Study: Module versioning

**07:20–09:00** Lab #1
- [ ] Create module structure:
  ```
  terraform/
  ├── main.tf
  ├── variables.tf
  ├── outputs.tf
  └── modules/
      └── vpc/
          ├── main.tf
          ├── variables.tf
          └── outputs.tf
  ```
- [ ] Create `modules/vpc/main.tf`:
  ```hcl
  resource "aws_vpc" "main" {
    cidr_block           = var.vpc_cidr
    enable_dns_hostnames = true
    enable_dns_support   = true
    
    tags = merge(
      var.tags,
      { Name = "${var.name_prefix}-vpc" }
    )
  }

  resource "aws_subnet" "public" {
    vpc_id                  = aws_vpc.main.id
    cidr_block              = var.public_subnet_cidr
    map_public_ip_on_launch = true
    availability_zone       = var.availability_zone
    
    tags = merge(
      var.tags,
      { Name = "${var.name_prefix}-public-subnet" }
    )
  }

  resource "aws_internet_gateway" "main" {
    vpc_id = aws_vpc.main.id
    
    tags = merge(
      var.tags,
      { Name = "${var.name_prefix}-igw" }
    )
  }

  resource "aws_route_table" "public" {
    vpc_id = aws_vpc.main.id
    
    route {
      cidr_block = "0.0.0.0/0"
      gateway_id = aws_internet_gateway.main.id
    }
    
    tags = merge(
      var.tags,
      { Name = "${var.name_prefix}-public-rt" }
    )
  }

  resource "aws_route_table_association" "public" {
    subnet_id      = aws_subnet.public.id
    route_table_id = aws_route_table.public.id
  }
  ```
- [ ] Create `modules/vpc/variables.tf`:
  ```hcl
  variable "name_prefix" {
    type = string
  }

  variable "vpc_cidr" {
    type    = string
    default = "10.0.0.0/16"
  }

  variable "public_subnet_cidr" {
    type    = string
    default = "10.0.1.0/24"
  }

  variable "availability_zone" {
    type = string
  }

  variable "tags" {
    type    = map(string)
    default = {}
  }
  ```
- [ ] Create `modules/vpc/outputs.tf`:
  ```hcl
  output "vpc_id" {
    value = aws_vpc.main.id
  }

  output "public_subnet_id" {
    value = aws_subnet.public.id
  }
  ```

**12:30–13:00** Micro Review
- [ ] Draw module structure and data flow

**18:30–20:00** Lab #2
- [ ] Use module in root `main.tf`:
  ```hcl
  module "vpc" {
    source = "./modules/vpc"
    
    name_prefix        = local.name_prefix
    vpc_cidr           = "10.0.0.0/16"
    public_subnet_cidr = "10.0.1.0/24"
    availability_zone  = data.aws_availability_zones.available.names[0]
    tags               = local.common_tags
  }

  data "aws_availability_zones" "available" {
    state = "available"
  }

  output "vpc_id" {
    value = module.vpc.vpc_id
  }
  ```
- [ ] Init, plan, apply
- [ ] Verify VPC created in AWS Console

**20:00–20:20** Teach-Back
- [ ] Explain: "Terraform modules and when/how to use them"

**20:20–20:30** Scorecard
- [ ] Update scorecard

---

### Day 18 (Tuesday, Mar 18)
**Focus**: Remote state with S3 backend + locking

**06:00–06:20** Review
- [ ] Review modules from Day 17
- [ ] Objective: Configure remote state backend for team collaboration

**06:20–07:20** Study
- [ ] Read: Terraform state security and collaboration
- [ ] Study: S3 backend configuration
- [ ] Study: State locking with DynamoDB

**07:20–09:00** Lab #1
- [ ] Manually create S3 bucket for state (via AWS Console or CLI):
  ```bash
  aws s3api create-bucket \
    --bucket my-terraform-state-$(date +%s) \
    --region us-east-1
  
  aws s3api put-bucket-versioning \
    --bucket <bucket-name> \
    --versioning-configuration Status=Enabled
  ```
- [ ] Create DynamoDB table for locking:
  ```bash
  aws dynamodb create-table \
    --table-name terraform-state-lock \
    --attribute-definitions AttributeName=LockID,AttributeType=S \
    --key-schema AttributeName=LockID,KeyType=HASH \
    --billing-mode PAY_PER_REQUEST \
    --region us-east-1
  ```
- [ ] Update `main.tf` backend configuration:
  ```hcl
  terraform {
    backend "s3" {
      bucket         = "your-terraform-state-bucket"
      key            = "task-api/dev/terraform.tfstate"
      region         = "us-east-1"
      dynamodb_table = "terraform-state-lock"
      encrypt        = true
    }
  }
  ```

**12:30–13:00** Micro Review
- [ ] Explain why remote state is important

**18:30–20:00** Lab #2
- [ ] Migrate existing state to S3:
  ```bash
  terraform init -migrate-state
  ```
- [ ] Verify state in S3 bucket
- [ ] Test locking: run `terraform plan` in two terminals simultaneously
- [ ] Practice state commands:
  - `terraform state pull` (download state)
  - `terraform state push` (upload state - careful!)
  - `terraform state mv` (rename resource)
  - `terraform state rm` (remove from state)

**20:00–20:20** Teach-Back
- [ ] Explain: "Remote state backends and why state locking matters"

**20:20–20:30** Scorecard
- [ ] Update scorecard

---

### Day 19 (Wednesday, Mar 19)
**Focus**: Provision EC2 instance with security group

**06:00–06:20** Review
- [ ] Review remote state from Day 18
- [ ] Objective: Create complete EC2 instance infrastructure

**06:20–07:20** Study
- [ ] Read: EC2 fundamentals (AMI, instance types, key pairs, user data)
- [ ] Study: Security groups (inbound/outbound rules)
- [ ] Study: IAM instance profiles

**07:20–09:00** Lab #1
- [ ] Create `modules/ec2/main.tf`:
  ```hcl
  data "aws_ami" "ubuntu" {
    most_recent = true
    owners      = ["099720109477"] # Canonical
    
    filter {
      name   = "name"
      values = ["ubuntu/images/hvm-ssd/ubuntu-jammy-22.04-amd64-server-*"]
    }
  }

  resource "aws_security_group" "app" {
    name_prefix = "${var.name_prefix}-app-"
    description = "Security group for ${var.name_prefix}"
    vpc_id      = var.vpc_id
    
    ingress {
      description = "Allow HTTP"
      from_port   = 80
      to_port     = 80
      protocol    = "tcp"
      cidr_blocks = ["0.0.0.0/0"]
    }
    
    ingress {
      description = "Allow SSH"
      from_port   = 22
      to_port     = 22
      protocol    = "tcp"
      cidr_blocks = var.ssh_cidr_blocks
    }
    
    ingress {
      description = "Allow App Port"
      from_port   = 5000
      to_port     = 5000
      protocol    = "tcp"
      cidr_blocks = ["0.0.0.0/0"]
    }
    
    egress {
      description = "Allow all outbound"
      from_port   = 0
      to_port     = 0
      protocol    = "-1"
      cidr_blocks = ["0.0.0.0/0"]
    }
    
    tags = merge(
      var.tags,
      { Name = "${var.name_prefix}-app-sg" }
    )
  }

  resource "aws_instance" "app" {
    ami                    = data.aws_ami.ubuntu.id
    instance_type          = var.instance_type
    subnet_id              = var.subnet_id
    vpc_security_group_ids = [aws_security_group.app.id]
    key_name               = var.key_name
    
    user_data = <<-EOF
      #!/bin/bash
      apt-get update
      apt-get install -y docker.io docker-compose
      systemctl enable docker
      systemctl start docker
    EOF
    
    tags = merge(
      var.tags,
      { Name = "${var.name_prefix}-app" }
    )
  }
  ```

**12:30–13:00** Micro Review
- [ ] Explain security group rules (ingress vs egress)

**18:30–20:00** Lab #2
- [ ] Create variables and outputs for EC2 module
- [ ] Use module in root main.tf
- [ ] Apply infrastructure
- [ ] SSH into instance and verify Docker installed
- [ ] Test security group rules with curl/telnet

**20:00–20:20** Teach-Back
- [ ] Explain: "How to provision EC2 instance with Terraform including security groups"

**20:20–20:30** Scorecard
- [ ] Update scorecard

---

### Day 20 (Thursday, Mar 20)
**Focus**: Idempotency + safe destroy/recreate workflows

**06:00–06:20** Review
- [ ] Review EC2 provisioning from Day 19
- [ ] Objective: Practice safe infrastructure changes

**06:20–07:20** Study
- [ ] Read: Terraform state drift and detection
- [ ] Study: Resource lifecycle (create_before_destroy, prevent_destroy)
- [ ] Study: Targeted applies and destroys

**07:20–09:00** Lab #1
- [ ] Practice state inspection:
  - `terraform state list`
  - `terraform state show <resource>`
  - `terraform show -json terraform.tfstate`
- [ ] Test drift detection:
  - Manually modify EC2 instance tag in AWS Console
  - Run `terraform plan` (see drift)
  - Run `terraform apply` (fix drift)
- [ ] Practice targeted operations:
  - `terraform plan -target=module.vpc`
  - `terraform apply -target=aws_s3_bucket.demo`
  - `terraform destroy -target=aws_instance.app`

**12:30–13:00** Micro Review
- [ ] Create checklist for safe infrastructure changes

**18:30–20:00** Lab #2
- [ ] Practice destroy and recreate workflow:
  1. Document current infrastructure (outputs, state)
  2. Run `terraform destroy`
  3. Verify all resources deleted in AWS Console
  4. Run `terraform apply`
  5. Verify infrastructure matches previous state
- [ ] Test idempotency: Run `terraform apply` multiple times, verify no changes
- [ ] Add lifecycle rules to critical resources:
  ```hcl
  lifecycle {
    prevent_destroy = true
  }
  ```

**20:00–20:20** Teach-Back
- [ ] Explain: "Terraform state drift, detection, and safe infrastructure management"

**20:20–20:30** Scorecard
- [ ] Update scorecard

---

### Day 21 (Friday, Mar 21)
**Focus**: Week 3 review + Terraform proficiency test

**06:00–06:20** Review
- [ ] Review all Terraform concepts from Week 3

**06:20–07:20** Study
- [ ] Review Terraform commands
- [ ] Review HCL syntax
- [ ] Review module structure

**07:20–09:00** Lab #1 (Timed challenges - no AI)
- [ ] Challenge 1 (30 min): Create VPC module from scratch with public/private subnets
- [ ] Challenge 2 (30 min): Provision EC2 instance with security group using module
- [ ] Challenge 3 (20 min): Configure remote state backend
- [ ] Challenge 4 (20 min): Detect and fix state drift

**12:30–13:00** Micro Review
- [ ] Self-quiz: Terraform interview questions

**18:30–20:00** Lab #2
- [ ] Interview prep:
  - "What is Terraform state and why is it important?"
  - "Explain the difference between variables and locals"
  - "How do you handle secrets in Terraform?"
  - "What's the purpose of state locking?"
  - "When should you use modules?"
- [ ] Build complete AWS infrastructure from memory
- [ ] Update Terraform troubleshooting runbook

**20:00–20:20** Teach-Back
- [ ] Record 10-minute presentation: "Terraform Infrastructure as Code Best Practices"

**20:20–20:30** Scorecard
- [ ] Update scorecard
- [ ] Calculate Week 3 mastery score

**Week 3 Mastery Check**:
- [ ] Can write: Terraform code following best practices
- [ ] Can explain: State management, modules, remote backend
- [ ] Can provision: AWS infrastructure (VPC, EC2, security groups)
- [ ] Can troubleshoot: State drift, locking issues, plan failures

---

## 🗓️ Week 4 (Mar 22–28): AWS CI/CD with GitHub Actions

**Goal**: Build complete CI/CD pipeline with GitHub Actions including security scans and deployment.

**🔐 DevSecOps Focus This Week**: Security-first CI/CD, SAST/SCA/container scanning, secrets management, SARIF reports

### Main Topics to Learn
- **GitHub Actions Fundamentals**: Workflows, jobs, steps, runners, triggers
- **Pipeline Stages**: Lint, test, security scan, build, push, deploy
- **Security Tools**: Bandit (SAST), Safety (SCA - dependency scan), Trivy (container scan)
- **Secrets Management**: GitHub Secrets, AWS OIDC (no long-lived credentials), never log secrets
- **Deployment Strategies**: Rolling deployment, rollback procedures
- **Failure Handling**: Retry logic, notifications, manual approvals
- **Security Gates**: Fail on HIGH/CRITICAL CVEs, SARIF integration with GitHub Security tab

### Project: Complete CI/CD Pipeline for Task API

---

### Day 22 (Saturday, Mar 22)
**Focus**: GitHub Actions basics + first workflow

**06:00–06:20** Review
- [ ] Review Week 3 Terraform highlights
- [ ] Objective: Create first GitHub Actions workflow

**06:20–07:20** Study
- [ ] Read: GitHub Actions architecture
- [ ] Study: Workflow syntax (on, jobs, steps, runs-on)
- [ ] Study: GitHub-hosted runners

**07:20–09:00** Lab #1
- [ ] Create `.github/workflows/hello.yml`:
  ```yaml
  name: Hello World
  
  on:
    push:
      branches: [main, develop]
    pull_request:
      branches: [main]
  
  jobs:
    greet:
      runs-on: ubuntu-latest
      steps:
        - name: Checkout code
          uses: actions/checkout@v3
        
        - name: Say hello
          run: echo "Hello from GitHub Actions!"
        
        - name: Show environment
          run: |
            echo "Runner OS: $RUNNER_OS"
            echo "Workspace: $GITHUB_WORKSPACE"
            echo "SHA: $GITHUB_SHA"
  ```
- [ ] Commit and push
- [ ] View workflow run in GitHub Actions tab
- [ ] Check logs and understand output

**12:30–13:00** Micro Review
- [ ] Draw GitHub Actions workflow diagram

**18:30–20:00** Lab #2
- [ ] Create `.github/workflows/lint.yml`:
  ```yaml
  name: Lint
  
  on: [push, pull_request]
  
  jobs:
    lint:
      runs-on: ubuntu-latest
      steps:
        - uses: actions/checkout@v3
        
        - name: Set up Python
          uses: actions/setup-python@v4
          with:
            python-version: '3.11'
        
        - name: Install dependencies
          run: |
            pip install ruff black isort
        
        - name: Run ruff
          run: ruff check .
        
        - name: Run black
          run: black --check .
        
        - name: Run isort
          run: isort --check-only .
  ```
- [ ] Push and verify workflow runs
- [ ] Intentionally introduce linting error, verify it fails

**20:00–20:20** Teach-Back
- [ ] Explain: "GitHub Actions workflow structure and execution model"

**20:20–20:30** Scorecard
- [ ] Update scorecard

---

### Day 23 (Sunday, Mar 23)
**Focus**: Add test stage with pytest

**06:00–06:20** Review
- [ ] Review GitHub Actions basics from Day 22
- [ ] Objective: Add automated testing to pipeline

**06:20–07:20** Study
- [ ] Read: GitHub Actions services (for PostgreSQL)
- [ ] Study: Matrix builds
- [ ] Study: Caching dependencies

**07:20–09:00** Lab #1
- [ ] Create `.github/workflows/test.yml`:
  ```yaml
  name: Test
  
  on: [push, pull_request]
  
  jobs:
    test:
      runs-on: ubuntu-latest
      
      services:
        postgres:
          image: postgres:15
          env:
            POSTGRES_PASSWORD: postgres
          options: >-
            --health-cmd pg_isready
            --health-interval 10s
            --health-timeout 5s
            --health-retries 5
          ports:
            - 5432:5432
      
      steps:
        - uses: actions/checkout@v3
        
        - name: Set up Python
          uses: actions/setup-python@v4
          with:
            python-version: '3.11'
        
        - name: Cache dependencies
          uses: actions/cache@v3
          with:
            path: ~/.cache/pip
            key: ${{ runner.os }}-pip-${{ hashFiles('requirements.txt') }}
        
        - name: Install dependencies
          run: |
            pip install -r requirements.txt
            pip install pytest pytest-cov
        
        - name: Run tests
          env:
            DATABASE_URL: postgresql://postgres:postgres@localhost:5432/testdb
          run: |
            pytest tests/ -v --cov --cov-report=xml
        
        - name: Upload coverage
          uses: codecov/codecov-action@v3
          with:
            files: ./coverage.xml
  ```

**12:30–13:00** Micro Review
- [ ] Explain how GitHub Actions services work

**18:30–20:00** Lab #2
- [ ] Add matrix build for multiple Python versions:
  ```yaml
  strategy:
    matrix:
      python-version: ['3.10', '3.11', '3.12']
  ```
- [ ] Test pipeline with intentional test failure
- [ ] Add status badge to README.md
- [ ] Verify coverage report uploads

**20:00–20:20** Teach-Back
- [ ] Explain: "How to set up automated testing in CI/CD pipeline"

**20:20–20:30** Scorecard
- [ ] Update scorecard

---

### Day 24 (Monday, Mar 24)
**Focus**: Security scanning (Bandit, Safety, Trivy)

**06:00–06:20** Review
- [ ] Review test stage from Day 23
- [ ] Objective: Add security scanning to pipeline

**06:20–07:20** Study
- [ ] Read: SAST vs DAST
- [ ] Study: Bandit (Python security scanner)
- [ ] Study: Safety (dependency vulnerability scanner)
- [ ] Study: Trivy (container scanner)

**07:20–09:00** Lab #1
- [ ] Create `.github/workflows/security.yml`:
  ```yaml
  name: Security
  
  on: [push, pull_request]
  
  jobs:
    sast:
      name: Static Analysis
      runs-on: ubuntu-latest
      steps:
        - uses: actions/checkout@v3
        
        - name: Set up Python
          uses: actions/setup-python@v4
          with:
            python-version: '3.11'
        
        - name: Install security tools
          run: |
            pip install bandit safety
        
        - name: Run Bandit
          run: |
            bandit -r . -f json -o bandit-report.json || true
            bandit -r . -f screen
        
        - name: Run Safety
          run: |
            safety check --json > safety-report.json || true
            safety check
        
        - name: Upload security reports
          uses: actions/upload-artifact@v3
          if: always()
          with:
            name: security-reports
            path: |
              bandit-report.json
              safety-report.json
    
    container-scan:
      name: Container Security
      runs-on: ubuntu-latest
      steps:
        - uses: actions/checkout@v3
        
        - name: Build image
          run: docker build -t task-api:test .
        
        - name: Run Trivy
          uses: aquasecurity/trivy-action@master
          with:
            image-ref: 'task-api:test'
            format: 'sarif'
            output: 'trivy-results.sarif'
        
        - name: Upload Trivy results
          uses: github/codeql-action/upload-sarif@v2
          with:
            sarif_file: 'trivy-results.sarif'
  ```

**12:30–13:00** Micro Review
- [ ] List 3 types of security scans in your pipeline

**18:30–20:00** Lab #2
- [ ] Run security scans locally:
  - `bandit -r . -ll` (high severity only)
  - `safety check`
  - `docker run --rm -v $(pwd):/app aquasec/trivy fs /app`
- [ ] Fix any high-severity issues found
- [ ] Verify pipeline passes security gates

**20:00–20:20** Teach-Back
- [ ] Explain: "Security scanning in CI/CD and types of vulnerabilities to detect"

**20:20–20:30** Scorecard
- [ ] Update scorecard

---

### Day 25 (Tuesday, Mar 25)
**Focus**: Build and push Docker image to registry

**06:00–06:20** Review
- [ ] Review security scanning from Day 24
- [ ] Objective: Automate Docker image build and push to ECR

**06:20–07:20** Study
- [ ] Read: Docker image tagging strategies
- [ ] Study: AWS ECR (Elastic Container Registry)
- [ ] Study: GitHub OIDC for AWS authentication

**07:20–09:00** Lab #1
- [ ] Create ECR repository (manual or Terraform):
  ```bash
  aws ecr create-repository \
    --repository-name task-api \
    --region us-east-1
  ```
- [ ] Create `.github/workflows/build.yml`:
  ```yaml
  name: Build and Push
  
  on:
    push:
      branches: [main, develop]
  
  env:
    AWS_REGION: us-east-1
    ECR_REPOSITORY: task-api
  
  jobs:
    build:
      runs-on: ubuntu-latest
      
      permissions:
        id-token: write
        contents: read
      
      steps:
        - uses: actions/checkout@v3
        
        - name: Configure AWS credentials
          uses: aws-actions/configure-aws-credentials@v2
          with:
            role-to-assume: ${{ secrets.AWS_ROLE_ARN }}
            aws-region: ${{ env.AWS_REGION }}
        
        - name: Login to Amazon ECR
          id: login-ecr
          uses: aws-actions/amazon-ecr-login@v1
        
        - name: Build, tag, and push image
          env:
            ECR_REGISTRY: ${{ steps.login-ecr.outputs.registry }}
            IMAGE_TAG: ${{ github.sha }}
          run: |
            docker build -t $ECR_REGISTRY/$ECR_REPOSITORY:$IMAGE_TAG .
            docker tag $ECR_REGISTRY/$ECR_REPOSITORY:$IMAGE_TAG \
              $ECR_REGISTRY/$ECR_REPOSITORY:latest
            docker push $ECR_REGISTRY/$ECR_REPOSITORY:$IMAGE_TAG
            docker push $ECR_REGISTRY/$ECR_REPOSITORY:latest
        
        - name: Output image URI
          run: |
            echo "Image pushed: ${{ steps.login-ecr.outputs.registry }}/${{ env.ECR_REPOSITORY }}:${{ github.sha }}"
  ```

**12:30–13:00** Micro Review
- [ ] Explain image tagging strategy (SHA + latest)

**18:30–20:00** Lab #2
- [ ] Configure AWS OIDC for GitHub Actions (create IAM role)
- [ ] Add `AWS_ROLE_ARN` to GitHub Secrets
- [ ] Test pipeline end-to-end
- [ ] Verify image in ECR
- [ ] Test pulling image locally

**20:00–20:20** Teach-Back
- [ ] Explain: "Docker image build and registry push in CI/CD"

**20:20–20:30** Scorecard
- [ ] Update scorecard

---

### Day 26 (Wednesday, Mar 26)
**Focus**: Deployment stage + rollback strategy

**06:00–06:20** Review
- [ ] Review build stage from Day 25
- [ ] Objective: Add automated deployment to EC2

**06:20–07:20** Study
- [ ] Read: Deployment strategies (rolling, blue-green, canary)
- [ ] Study: SSH deployment via GitHub Actions
- [ ] Study: Rollback procedures

**07:20–09:00** Lab #1
- [ ] Create deployment script `scripts/deploy.sh`:
  ```bash
  #!/bin/bash
  set -euo pipefail

  IMAGE_URI=$1
  
  echo "Pulling latest image: $IMAGE_URI"
  docker pull "$IMAGE_URI"
  
  echo "Stopping old container..."
  docker stop task-api || true
  docker rm task-api || true
  
  echo "Starting new container..."
  docker run -d \
    --name task-api \
    -p 5000:5000 \
    --restart unless-stopped \
    -e DATABASE_URL="$DATABASE_URL" \
    "$IMAGE_URI"
  
  echo "Waiting for health check..."
  sleep 10
  
  if curl -f http://localhost:5000/health; then
    echo "Deployment successful!"
    docker image prune -f
  else
    echo "Health check failed, rolling back..."
    exit 1
  fi
  ```
- [ ] Make executable and test locally

**12:30–13:00** Micro Review
- [ ] Walk through deployment script line by line

**18:30–20:00** Lab #2
- [ ] Add deploy job to workflow:
  ```yaml
  deploy:
    needs: [lint, test, security, build]
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    
    steps:
      - uses: actions/checkout@v3
      
      - name: Configure AWS credentials
        uses: aws-actions/configure-aws-credentials@v2
        with:
          role-to-assume: ${{ secrets.AWS_ROLE_ARN }}
          aws-region: us-east-1
      
      - name: Get ECR image URI
        id: image
        run: |
          aws ecr describe-images \
            --repository-name task-api \
            --image-ids imageTag=${{ github.sha }} \
            --query 'imageDetails[0].imageTags[0]' \
            --output text
      
      - name: Deploy to EC2
        env:
          PRIVATE_KEY: ${{ secrets.EC2_SSH_KEY }}
          HOST: ${{ secrets.EC2_HOST }}
          USER: ubuntu
        run: |
          echo "$PRIVATE_KEY" > key.pem
          chmod 600 key.pem
          scp -i key.pem -o StrictHostKeyChecking=no \
            scripts/deploy.sh $USER@$HOST:/tmp/
          ssh -i key.pem -o StrictHostKeyChecking=no $USER@$HOST \
            "bash /tmp/deploy.sh <image-uri>"
  ```
- [ ] Add EC2 SSH key to GitHub Secrets
- [ ] Test deployment

**20:00–20:20** Teach-Back
- [ ] Explain: "Automated deployment strategy and rollback procedures"

**20:20–20:30** Scorecard
- [ ] Update scorecard

---

### Day 27 (Thursday, Mar 27)
**Focus**: Pipeline orchestration + failure handling

**06:00–06:20** Review
- [ ] Review deployment from Day 26
- [ ] Objective: Complete end-to-end pipeline with proper job dependencies

**06:20–07:20** Study
- [ ] Read: GitHub Actions job dependencies (needs)
- [ ] Study: Conditional execution (if)
- [ ] Study: Manual approvals (environments)

**07:20–09:00** Lab #1
- [ ] Create complete pipeline `.github/workflows/ci-cd.yml`:
  ```yaml
  name: CI/CD Pipeline
  
  on:
    push:
      branches: [main, develop]
    pull_request:
      branches: [main]
  
  env:
    AWS_REGION: us-east-1
    ECR_REPOSITORY: task-api
  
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
      needs: lint
      services:
        postgres:
          image: postgres:15
          env:
            POSTGRES_PASSWORD: postgres
          options: >-
            --health-cmd pg_isready
            --health-interval 10s
          ports:
            - 5432:5432
      steps:
        - uses: actions/checkout@v3
        - uses: actions/setup-python@v4
          with:
            python-version: '3.11'
        - run: pip install -r requirements.txt pytest pytest-cov
        - run: pytest tests/ -v --cov
          env:
            DATABASE_URL: postgresql://postgres:postgres@localhost:5432/test
    
    security:
      runs-on: ubuntu-latest
      needs: lint
      steps:
        - uses: actions/checkout@v3
        - uses: actions/setup-python@v4
          with:
            python-version: '3.11'
        - run: pip install bandit safety
        - run: bandit -r . || true
        - run: safety check || true
    
    build:
      runs-on: ubuntu-latest
      needs: [test, security]
      if: github.ref == 'refs/heads/main' || github.ref == 'refs/heads/develop'
      permissions:
        id-token: write
        contents: read
      steps:
        - uses: actions/checkout@v3
        - uses: aws-actions/configure-aws-credentials@v2
          with:
            role-to-assume: ${{ secrets.AWS_ROLE_ARN }}
            aws-region: ${{ env.AWS_REGION }}
        - uses: aws-actions/amazon-ecr-login@v1
          id: login-ecr
        - name: Build and push
          env:
            ECR_REGISTRY: ${{ steps.login-ecr.outputs.registry }}
          run: |
            docker build -t $ECR_REGISTRY/$ECR_REPOSITORY:${{ github.sha }} .
            docker push $ECR_REGISTRY/$ECR_REPOSITORY:${{ github.sha }}
    
    deploy-dev:
      runs-on: ubuntu-latest
      needs: build
      if: github.ref == 'refs/heads/develop'
      environment: development
      steps:
        - name: Deploy to dev
          run: echo "Deploying to development..."
    
    deploy-prod:
      runs-on: ubuntu-latest
      needs: build
      if: github.ref == 'refs/heads/main'
      environment: production
      steps:
        - name: Deploy to production
          run: echo "Deploying to production..."
  ```

**12:30–13:00** Micro Review
- [ ] Draw complete pipeline flow diagram

**18:30–20:00** Lab #2
- [ ] Configure GitHub Environments (Settings → Environments)
  - Add "development" environment (auto-deploy)
  - Add "production" environment (required reviewers)
- [ ] Test full pipeline on develop branch
- [ ] Test production deployment with manual approval
- [ ] Add Slack/email notifications on failure

**20:00–20:20** Teach-Back
- [ ] Explain: "Complete CI/CD pipeline architecture and failure handling"

**20:20–20:30** Scorecard
- [ ] Update scorecard

---

### Day 28 (Friday, Mar 28)
**Focus**: Week 4 review + pipeline optimization

**06:00–06:20** Review
- [ ] Review all CI/CD concepts from Week 4

**06:20–07:20** Study
- [ ] Review pipeline best practices
- [ ] Study: Caching strategies
- [ ] Study: Parallel job execution

**07:20–09:00** Lab #1
- [ ] Optimize pipeline:
  - Add dependency caching
  - Parallelize independent jobs
  - Optimize Docker build caching
- [ ] Measure pipeline execution time before/after optimization
- [ ] Document optimizations made

**12:30–13:00** Micro Review
- [ ] List 5 pipeline optimization techniques

**18:30–20:00** Lab #2
- [ ] Interview prep:
  - "Explain CI vs CD vs Continuous Deployment"
  - "How do you handle secrets in CI/CD?"
  - "Describe your deployment strategy"
  - "How would you implement rollback?"
  - "What security scans should every pipeline have?"
- [ ] Build complete pipeline from memory
- [ ] Update CI/CD troubleshooting runbook

**20:00–20:20** Teach-Back
- [ ] Record 10-minute presentation: "Production-Ready CI/CD Pipeline Design"

**20:20–20:30** Scorecard
- [ ] Update scorecard
- [ ] Calculate Week 4 mastery score

**Week 4 Mastery Check**:
- [ ] Can build: Complete CI/CD pipeline with all stages
- [ ] Can explain: Security scanning, deployment strategies, rollback
- [ ] Can troubleshoot: Pipeline failures, deployment issues
- [ ] Can optimize: Pipeline performance and reliability

---

## 🗓️ Week 5 (Mar 29–31): Capstone + Interview Prep

**Goal**: Build complete project from scratch, inject failures, and practice explaining everything.

### Day 29 (Saturday, Mar 29)
**Focus**: Capstone project (time-boxed build from zero)

**06:00–06:20** Review
- [ ] Review all 4 weeks of learning
- [ ] Objective: Build complete stack from memory in 6 hours

**06:20–09:00** Capstone Part 1
- [ ] From empty directory, build:
  1. Dockerfile (optimized)
  2. docker-compose.yml (app + db + redis)
  3. Terraform VPC module
  4. Terraform EC2 module
  5. Remote state configuration

**12:30–13:00** Break
- [ ] Review progress, adjust plan

**18:30–20:30** Capstone Part 2
- [ ] Complete:
  6. GitHub Actions CI/CD pipeline (all stages)
  7. Security scans configured
  8. Deployment script
  9. Full documentation (README)
- [ ] Test end-to-end: commit → pipeline → deployment

**Time Tracking**:
- Target: 6 hours total
- Actual: _____ hours
- Blockers: _____

**Scorecard**:
- [ ] Update final capstone scorecard

---

### Day 30 (Sunday, Mar 30)
**Focus**: Failure injection + recovery drills

**06:00–06:20** Review
- [ ] Review capstone project from Day 29
- [ ] Objective: Practice troubleshooting under time pressure

**06:20–09:00** Failure Scenarios (30 min each, no AI)
- [ ] **Scenario 1**: EC2 instance crash
  - Simulate: Stop instance
  - Diagnose: Check logs, status
  - Recover: Restart, verify health
  - Document: RCA and prevention
  
- [ ] **Scenario 2**: Container restart loop
  - Inject: Bad environment variable
  - Diagnose: Container logs, exit code
  - Recover: Fix config, redeploy
  - Document: Troubleshooting steps
  
- [ ] **Scenario 3**: Pipeline failure (security scan)
  - Inject: Add vulnerable dependency
  - Diagnose: Read scan output
  - Recover: Update dependency
  - Document: Security response process
  
- [ ] **Scenario 4**: Database connection failure
  - Inject: Wrong DATABASE_URL
  - Diagnose: App logs, network check
  - Recover: Fix connection string
  - Document: Connection troubleshooting

**12:30–13:00** Review
- [ ] Review recovery procedures

**18:30–20:30** Incident Response Practice
- [ ] Create runbooks for each scenario
- [ ] Practice explaining each to camera (5 min each)
- [ ] Build troubleshooting flowcharts
- [ ] Update personal ops wiki

**Scorecard**:
- [ ] Track recovery time for each scenario
- [ ] Note what you Googled vs what you remembered

---

### Day 31 (Monday, Mar 31)
**Focus**: Mock interview + architecture presentation

**06:00–06:20** Review
- [ ] Review all March learning

**06:20–09:00** Interview Question Practice
Prepare 5-minute answers for:
- [ ] "Walk me through your CI/CD pipeline"
- [ ] "How would you debug a service that's down?"
- [ ] "Explain your Terraform module structure"
- [ ] "How do you handle secrets in your workflow?"
- [ ] "Describe Docker networking in your setup"
- [ ] "What security measures are in your pipeline?"
- [ ] "How would you scale this architecture?"
- [ ] "Explain your disaster recovery strategy"

**12:30–13:00** Architecture Review
- [ ] Draw complete architecture diagram on whiteboard
- [ ] Explain each component and why it exists

**18:30–20:00** Final Presentation
- [ ] Record 30-minute architecture walkthrough covering:
  1. Application overview
  2. Docker containerization decisions
  3. Networking setup
  4. Terraform infrastructure
  5. CI/CD pipeline stages
  6. Security measures
  7. Monitoring approach
  8. Failure scenarios and recovery
  9. What you'd improve next
  
**20:00–20:30** March Retrospective
- [ ] Calculate overall March mastery score
- [ ] List top 3 strengths gained
- [ ] List top 3 areas for April focus
- [ ] Write reflection on journey

**Final March Scorecard**:
```
Overall Mastery Score: ___ /10

Week 1 (Networking + Python): ___ /10
Week 2 (Docker): ___ /10
Week 3 (Terraform): ___ /10
Week 4 (CI/CD): ___ /10
Week 5 (Capstone): ___ /10

Commands mastered: ___ /100
Concepts explained clearly: ___ /50
Incidents debugged solo: ___ /20
Projects built end-to-end: ___ /5

Ready for interviews: YES / NO / ALMOST
```

---

## 🎯 March Success Criteria

By March 31, you should be able to:

**Without AI assistance:**
1. ✅ Troubleshoot network connectivity issues using systematic checklist
2. ✅ Build and debug Docker containers with custom networks
3. ✅ Write Terraform modules and manage infrastructure state
4. ✅ Design and implement complete CI/CD pipeline
5. ✅ Explain every architectural decision clearly

**In interviews:**
1. ✅ Confidently describe your DevOps workflow
2. ✅ Walk through architecture diagrams you drew
3. ✅ Explain troubleshooting methodology with examples
4. ✅ Discuss trade-offs in technology choices
5. ✅ Speak the language: state, drift, layers, orchestration, idempotency

**With other engineers:**
1. ✅ Use format: "I used X because Y, verified with Z"
2. ✅ Reference specific commands/tools by name
3. ✅ Articulate failure scenarios and recovery paths
4. ✅ Ask informed questions about unfamiliar tools

---

## 🚀 April Preview (Tools to Add)

After March foundation, you can expand to:

### **Primary Focus: Advanced DevSecOps (April-May)**
- **HashiCorp Vault** (Secrets management, dynamic credentials, rotation)
- **AWS Security Services** (GuardDuty, SecurityHub, Inspector, Macie)
- **Compliance as Code** (InSpec, Open Policy Agent, Checkov advanced)
- **Security Monitoring** (SIEM basics, CloudWatch security insights, threat detection)
- **Container Security Deep Dive** (Falco runtime security, image signing, admission controllers)
- **Advanced Scanning** (DAST with OWASP ZAP, penetration testing basics)
- **Supply Chain Security** (SBOM generation, dependency provenance, Sigstore)
- **Security Incident Response** (Playbooks, forensics basics, breach response)

### **Supporting Skills**
- **Kubernetes** (EKS setup, deployments, services, ingress, K8s security)
- **Monitoring** (Prometheus, Grafana, security metrics, alert management)
- **Configuration Management** (Ansible playbooks with security hardening)
- **Advanced CI/CD** (Jenkins with security gates, ArgoCD with policy enforcement)
- **Service Mesh** (Istio with mTLS, security policies)

### **April DevSecOps Project Ideas**
1. **Secure Multi-Tier App**: Implement zero-trust architecture on AWS
2. **Security Automation**: Build security scanning automation with Vault integration
3. **Compliance Pipeline**: Automated CIS benchmark checking in CI/CD
4. **Incident Response Lab**: Simulate and respond to security incidents
5. **K8s Security**: Deploy app on EKS with Pod Security Standards and network policies

### **DevSecOps Certification Prep (April-June)**
- Target: **AWS Certified Security – Specialty**
- Study path: 2 hours/day for 8-10 weeks
- Practice exams + hands-on labs
- Focus areas: Identity & access, detective controls, infrastructure security, data protection, incident response

But only after March is complete. One lane at a time.

---

## 📋 Daily Checklist Template (Print This)

```
Date: _________
Day: ___ of March Intensive

Morning (06:00-09:00)
□ Reviewed yesterday's notes (20 min)
□ Studied today's topic (60 min)
□ Lab practice session 1 (100 min)

Midday (12:30-13:00)
□ Recall quiz (no notes)

Evening (18:30-20:30)
□ Lab practice session 2 (90 min)
□ Teach-back recording (20 min)
□ Scorecard update (10 min)

Today's Score:
Commands: ___ /20
Tasks without AI: ___ /5
Debugging: ___ /3
Explain clarity: ___ /5

🔐 Security Score:
Vulnerabilities found & fixed: ___ /3
Security best practices applied: ___ /5
No secrets in code/logs: ✅ / ❌

Mastery Level:
[Topic]: 0 | 1 | 2

Tomorrow's Focus:
____________________
```

---

## 🔐 Quick Security Wins (Start Today!)

These are simple security improvements you can implement immediately in your current projects:

### **1. Install Security Tools (5 minutes)**
```bash
# Python security tools
pip install bandit safety

# Container scanning
docker pull aquasec/trivy

# Terraform security
choco install tfsec  # Windows
# or: brew install tfsec  # Mac/Linux
```

### **2. Daily Security Checks (Add to your routine)**
```bash
# Before every commit:
bandit -r . -ll  # Check Python code for security issues
safety check     # Check dependencies for vulnerabilities

# Before pushing Docker images:
trivy image your-image:tag

# Before applying Terraform:
tfsec .
```

### **3. Secure Your Current Code (30 minutes)**
```python
# ❌ BAD: Hardcoded secrets
DATABASE_URL = "postgresql://user:password123@localhost/db"

# ✅ GOOD: Environment variables
import os
DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise ValueError("DATABASE_URL environment variable not set")

# ❌ BAD: Logging sensitive data
logger.info(f"Connecting with password: {password}")

# ✅ GOOD: Never log secrets
logger.info("Connecting to database...")

# ❌ BAD: Weak random
import random
token = random.randint(1000, 9999)

# ✅ GOOD: Cryptographically secure random
import secrets
token = secrets.token_urlsafe(32)
```

### **4. Dockerfile Security (10 minutes)**
```dockerfile
# ❌ BAD
FROM python:3.11
COPY . .
RUN pip install -r requirements.txt
CMD ["python", "app.py"]

# ✅ GOOD
FROM python:3.11-slim  # Minimal image
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .

# Create non-root user
RUN useradd -m -u 1000 appuser && \
    chown -R appuser:appuser /app
USER appuser  # Never run as root

# Health check
HEALTHCHECK CMD curl -f http://localhost:5000/health || exit 1

CMD ["gunicorn", "app:app"]
```

### **5. Git Security (5 minutes)**
```bash
# Install git-secrets
git clone https://github.com/awslabs/git-secrets.git
cd git-secrets
make install

# Set up in your repo
cd your-project
git secrets --install
git secrets --register-aws

# Scan existing commits
git secrets --scan-history
```

### **6. File Permissions (2 minutes)**
```bash
# Secure sensitive files
chmod 600 .env          # Only owner can read/write
chmod 600 ~/.ssh/id_rsa # SSH private key
chmod 644 config.yaml   # Config files (readable by others)
chmod 700 scripts/      # Script directory

# Never use 777!
# chmod 777 file  # ❌ Everyone can do everything
```

### **7. AWS Security Basics (10 minutes)**
```bash
# Enable MFA on your account (do this NOW!)
# Go to IAM → Users → Your user → Security credentials → Enable MFA

# Use IAM roles instead of access keys when possible
# Check for exposed keys:
aws iam get-credential-report

# Enable CloudTrail (audit logging)
aws cloudtrail create-trail --name my-trail --s3-bucket-name my-bucket

# Check security group rules
aws ec2 describe-security-groups --query 'SecurityGroups[?IpPermissions[?FromPort==`22` && IpRanges[?CidrIp==`0.0.0.0/0`]]]'
```

---

## ⚡ Emergency Protocols

**If you're stuck on something for >30 minutes:**
1. First 10 min: Check logs, docs, man pages
2. Next 10 min: Review your notes from similar tasks
3. Next 10 min: Search official documentation
4. After 30 min: Use AI for hints (not full solution)
5. After solving: Update runbook with solution

**If you fall behind schedule:**
- Don't skip ahead
- Reduce scope of that day's lab (80% is better than incomplete)
- Note gaps to revisit
- Stay on weekly track

**If you're ahead of schedule:**
- Deepen current topic (don't skip forward)
- Add failure scenarios
- Optimize what you built
- Write better documentation

---

**Remember**: March goal is NOT to learn everything. It's to build unshakeable confidence in your core stack. Depth over breadth. Repetition over novelty. Explanation over implementation.

**You got this. Let's build that muscle memory.** 💪
