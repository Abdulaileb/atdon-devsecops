# March 2026 Weekly Goals + Parallel DevSecOps Learning

> **Current Status**: Week 1 in progress (Mar 1-7)  
> **Remaining**: 3 weeks (Mar 8-28)  
> **Strategy**: Deep practice + parallel security knowledge building

---

## 📅 Week 1 (Mar 1-7) - CURRENT WEEK

### Primary Learning
- **Linux Networking**: Processes, ports, DNS, network commands
- **Python Ops Scripts**: Health checks, log parsing, automation
- **Objective**: Systematic troubleshooting methodology

### DevSecOps Focus
- Linux security hardening (file permissions, user management)
- Secure Python coding (no hardcoded secrets, input validation)
- Security event detection in logs

### Weekly Deliverables
- [ ] 50 Linux commands mastered (recall without notes)
- [ ] 3 Python ops scripts written and tested
- [ ] Troubleshooting checklist documented
- [ ] 5-minute teach-back recording on networking

### Parallel Reading (15-20 min/day)
- OWASP Top 10 (skim sections 1-3)
- "Secure Python Development" primer
- AWS shared responsibility model (1-page summary)

### Security Wins This Week
- [ ] Install Bandit, Safety locally
- [ ] Remove any hardcoded secrets from your code
- [ ] Create `.env` file for secrets
- [ ] Set up git-secrets hooks

---

## 📅 Week 2 (Mar 8-14) - DOCKER & CONTAINER SECURITY

### Primary Learning
- **Docker Lifecycle**: Images, containers, compose, networking
- **Container Debugging**: Logs, exec, restart policies, crash loops
- **Objective**: Build and troubleshoot multi-container apps

### DevSecOps Focus (60% of learning this week)
- **Non-root users** in Dockerfile (security best practice)
- **Minimal base images** (alpine, slim, distroless comparison)
- **Image vulnerability scanning** with Trivy
- **Container runtime security** basics (reading logs for attacks)
- **Secrets in containers** (don't hardcode, use env vars)

### Weekly Deliverables
- [ ] Containerize Task API with security hardening
- [ ] Create docker-compose.yml with 3+ services + health checks
- [ ] Scan images with Trivy (zero HIGH vulns)
- [ ] Dockerfile security audit (non-root user, multi-stage build, minimal image)
- [ ] 5-minute teach-back: Docker networking explained

### Parallel Reading (20 min/day)
- **"Container Security" by Liz Rice** (first 2 chapters)
- CIS Docker Benchmark (critical controls only)
- NIST container security recommendations
- Trivy vulnerability database concepts

### Security Wins This Week
- [ ] All Docker images run as non-root user
- [ ] No secrets in Dockerfile or environment
- [ ] All images scanned with Trivy (pass, fix, document)
- [ ] No `latest` tags used (use specific versions)
- [ ] Dockerfile linting with Hadolint (optional but helpful)

### Study Resources
```bash
# Docker security best practices
https://docs.docker.com/engine/security/

# Trivy documentation
https://github.com/aquasecurity/trivy

# CIS Docker Benchmarks
https://www.cisecurity.org/cis-benchmarks/
```

---

## 📅 Week 3 (Mar 15-21) - TERRAFORM & INFRASTRUCTURE SECURITY

### Primary Learning
- **Terraform Workflow**: init → plan → apply → destroy, state management
- **Modules & Reusability**: Structure, inputs, outputs, versioning
- **Remote State**: S3 backend, locking, encryption
- **AWS Infrastructure**: VPC, security groups, EC2, IAM

### DevSecOps Focus (65% of learning this week)
- **IAM Least Privilege** (most critical security concept)
- **Network Segmentation** (public/private subnets, security groups)
- **Infrastructure as Code Security** (tfsec scanning, policy enforcement)
- **Encryption**: At rest (EBS, S3), in transit (TLS), KMS key management
- **State File Security** (encryption enabled, access control, no secrets in state)
- **Secret Management in Terraform** (no hardcoded values, use AWS Secrets Manager/Vault)

### Weekly Deliverables
- [ ] Terraform modules created (VPC, EC2, networking)
- [ ] Remote state configured in S3 with encryption
- [ ] All resources tagged properly (Environment, Owner, CostCenter)
- [ ] Infrastructure scanned with tfsec (zero CRITICAL)
- [ ] IAM policy follows least privilege principle
- [ ] 5-minute teach-back: Terraform state management and security

### Parallel Reading (25 min/day)
- **"Terraform: Up & Running" by Yevgeniy Brikman** (chapters 7-9: best practices & production)
- AWS IAM best practices guide (official)
- CIS AWS Foundations Benchmark (skim security-critical sections)
- Zero Trust Architecture principles (brief intro)

### Security Wins This Week
- [ ] No hardcoded secrets in Terraform code
- [ ] State file encrypted at rest (S3 encryption enabled)
- [ ] State file has access control (IAM policy restricts who can read/write)
- [ ] DynamoDB state locking configured
- [ ] All EC2 instances have IAM roles (not long-lived access keys)
- [ ] Security groups follow least privilege (not 0.0.0.0/0 for everything)
- [ ] tfsec scan passes with zero CRITICAL issues
- [ ] All resources have proper tags

### Study Resources
```bash
# Terraform security best practices
https://registry.terraform.io/docs

# tfsec documentation
https://github.com/aquasecurity/tfsec

# AWS IAM best practices
https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html

# CIS AWS Benchmarks
https://www.cisecurity.org/cis-benchmarks/
```

### Deep Dive Topic: IAM Least Privilege
This is THE most important security concept. Spend quality time understanding:
- Difference between IAM Users, Roles, Policies, Groups
- When to use roles vs keys
- How to write restrictive policies (not `"Effect": "Allow", "Action": "*"`)
- Service-to-service authentication with roles
- Temporary credentials with STS (Security Token Service)

**Example**:
```hcl
# ❌ BAD: Overly permissive
resource "aws_iam_policy" "bad" {
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect   = "Allow"
      Action   = "ec2:*"  # Too broad!
      Resource = "*"
    }]
  })
}

# ✅ GOOD: Least privilege
resource "aws_iam_policy" "good" {
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect = "Allow"
      Action = [
        "ec2:DescribeInstances",
        "ec2:StartInstances",
        "ec2:StopInstances"
      ]
      Resource = "arn:aws:ec2:region:account:instance/i-*"
    }]
  })
}
```

---

## 📅 Week 4 (Mar 22-28) - CI/CD SECURITY PIPELINE

### Primary Learning
- **GitHub Actions Workflows**: Jobs, steps, runners, triggers
- **Pipeline Stages**: Lint → Test → Security Scan → Build → Push → Deploy
- **Deployment Strategies**: Rolling updates, rollback procedures

### DevSecOps Focus (70% of learning this week - CRITICAL)
- **SAST (Static Application Security Testing)**: Bandit for Python code scanning
- **SCA (Software Composition Analysis)**: Safety for dependency vulnerabilities
- **Container Image Scanning**: Trivy in pipeline, fail on HIGH/CRITICAL
- **Secrets Management**: GitHub Secrets, AWS OIDC (no long-lived credentials)
- **Security Gates**: Pipelines fail on security issues (non-negotiable)
- **SARIF Reports**: Integration with GitHub Security tab for visibility
- **Vulnerability Response Workflow**: How to handle discovered CVEs

### Weekly Deliverables
- [ ] Complete CI/CD pipeline with security gates
  - Lint stage (Ruff, Black, isort)
  - Test stage (pytest with coverage)
  - Security scan stage (Bandit + Safety)
  - Build stage (Docker image creation)
  - Container scan stage (Trivy)
  - Deploy stage (to AWS)
- [ ] All security scans integrated and passing (no critical vulns)
- [ ] GitHub Secrets configured for AWS credentials
- [ ] SARIF reports uploaded to GitHub Security tab
- [ ] Rollback procedure documented and tested
- [ ] 5-minute teach-back: Security-first CI/CD pipeline

### Parallel Reading (25 min/day)
- **"Continuous Delivery" by Jez Humble** (chapters on security & testing)
- OWASP CI/CD security risks
- NIST DevSecOps practices
- Supply chain security (SBOM basics)

### Security Wins This Week
- [ ] Every commit scanned with Bandit (SAST)
- [ ] Every commit checked with Safety (dependency vulns)
- [ ] Every Docker image scanned with Trivy before push
- [ ] Pipeline fails on HIGH/CRITICAL security issues
- [ ] No secrets in logs or environment (never logged)
- [ ] AWS credentials managed via OIDC (not long-lived access keys)
- [ ] Deployment requires manual approval for production
- [ ] Security scan results visible in GitHub Security tab (SARIF)
- [ ] Vulnerability response playbook created

### Study Resources
```bash
# GitHub Actions security best practices
https://docs.github.com/en/actions/security-guides

# OWASP CI/CD Security
https://owasp.org/www-community/attacks/OWASP_CI_CD_Security_Top_10

# Bandit (Python SAST)
https://bandit.readthedocs.io/

# Safety (dependency scanning)
https://safety.io/

# Trivy
https://github.com/aquasecurity/trivy

# NIST DevSecOps
https://www.nist.gov/publications/secure-software-development-framework-ssdf
```

### Deep Dive Topic: Security Gates in CI/CD
Understand the principle: **Fail early, fail safe, prevent bad code from reaching production**.

```yaml
# Example: Security gates in action
security:
  runs-on: ubuntu-latest
  steps:
    - name: Run Bandit (SAST)
      run: bandit -r . -f json -o bandit-report.json
    
    - name: Fail on HIGH severity
      run: |
        python -c "
        import json
        with open('bandit-report.json') as f:
            results = json.load(f)
            high_issues = [r for r in results['results'] if r['severity'] == 'HIGH']
            if high_issues:
                print(f'Found {len(high_issues)} HIGH severity issues')
                exit(1)
        "
```

---

## 🎯 Parallel DevSecOps Learning Schedule (Daily)

### **Daily 20-minute parallel security learning**
Intersperse this throughout your day:

```
Monday-Wednesday: Concept learning
- 10 min: Read one section from suggested resources
- 10 min: Take handwritten notes + 3 key takeaways

Thursday-Friday: Application
- 10 min: Review one security concept
- 10 min: Implement one security improvement to your code

Weekend: Consolidation
- 20 min: Watch one YouTube video on security topic
- 20 min: Write brief summary (teach-back style)
```

### Weekly Security Topics (Rotating Focus)
- **Week 1**: Input validation, secure coding basics
- **Week 2**: Container security, attack surface reduction
- **Week 3**: IAM & authentication, encryption essentials
- **Week 4**: Incident response, vulnerability management

---

## 📚 Recommended Books (Read in Order)

1. **"Security Engineering" by Ross Anderson** (chapters 1-3, skim others as reference)
   - Foundation for security thinking
   - Why security matters in design
   
2. **"Container Security" by Liz Rice** (full, practical focus)
   - Image security, runtime security
   - Real-world Docker/K8s security scenarios
   
3. **"Terraform: Up & Running" by Yevgeniy Brikman** (focus on chapters 7-9)
   - Production best practices
   - Managing state securely
   
4. **AWS Security documentation** (official, targeted reading)
   - IAM deep dive
   - Security best practices per service

5. **OWASP Top 10** (web security reference)
   - What vulnerabilities to prevent
   - How to fix them

---

## 🔐 Security Certifications Roadmap (After March)

### **April-May: AWS Cloud Practitioner + Terraform Associate**
- Continue your current exam prep
- Schedule exams for early May

### **May-July: AWS Security Specialty** (Target for your DevSecOps path)
- 2 hours/day study
- Focus areas that align with March learning:
  - Identity & access management
  - Data security (encryption, secrets)
  - Infrastructure security
  - Incident response

### **August+: CKS (Kubernetes Security Specialist)** (if you pursue Kubernetes)
- After mastering Kubernetes basics
- Advanced security in container orchestration

---

## 📊 Success Metrics (Track Weekly)

Create a simple spreadsheet with these columns:

| Week | Linux Cmds | Docker Skills | Python Scripts | TF Modules | Pipeline Stages | Security Scans | Interview Q's Answered |
|------|-----------|---------------|----------------|-----------|-----------------|-----------------|----------------------|
| 1    | 50/50     | -             | 3/3           | -         | -               | -               | 5/5                  |
| 2    | -         | 15/15         | -             | -         | -               | Trivy passing   | 5/5                  |
| 3    | -         | -             | -             | 5/5       | -               | tfsec passing   | 5/5                  |
| 4    | -         | -             | -             | -         | 6/6             | All passing     | 5/5                  |

---

## ⚡ Weekly Time Allocation

Total: ~4 hours/day = 28 hours/week

```
Morning (06:00-09:00): 3 hours
├─ 20 min: Review + objectives
├─ 60 min: Deep study (docs + handwritten notes)
└─ 100 min: Lab Block #1 (hands-on practice)

Midday (12:30-13:00): 30 min
└─ Recall quiz (no notes)

Evening (18:30-20:30): 2 hours
├─ 90 min: Lab Block #2 (break/fix scenarios)
├─ 20 min: Teach-back recording
└─ 10 min: Scorecard update

Parallel Learning: 20 min
└─ Interspersed throughout day (security reading)
```

---

## 🚀 End-of-March Checkpoint

By March 31, you should achieve:

### **Technical Skills**
- ✅ 100+ Linux/networking commands (muscle memory)
- ✅ 10+ deployable Docker containers (secure)
- ✅ Complete Terraform infrastructure (VPC, EC2, security groups, IAM)
- ✅ Full CI/CD pipeline (6 stages, security gates, SARIF reports)
- ✅ 5+ Python ops scripts (tested, secure, no hardcoded secrets)

### **Security Mindset**
- ✅ Understand least privilege principle deeply
- ✅ Can design secure infrastructure (defense in depth)
- ✅ Can respond to security vulnerabilities (escalation, patching)
- ✅ Can explain security trade-offs (performance vs security)

### **Interview Ready**
- ✅ Walk through your architecture without notes
- ✅ Explain every security decision
- ✅ Answer scenario-based questions ("What if...?")
- ✅ Speak fluently about DevSecOps concepts

---

## 💪 Motivational Checkpoint

You're on day 6/31 of intensive March training. This is where most people feel the momentum.

**By end of this week (Mar 7):**
- You'll understand Linux fundamentals deeply
- You'll have 3 production-ready scripts
- You'll be able to troubleshoot network issues systematically
- **You'll realize how much you've learned in just 7 days**

**The difference between Mar 1 and Mar 31 will be MASSIVE.**

Stay focused. One week at a time. 🔥

---

**Questions about any week? Ask. Stuck on something? Document it. But keep moving forward.**

You've got this. Keep going! 💪
