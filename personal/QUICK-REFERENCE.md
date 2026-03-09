# DevSecOps Quick Reference Guide

> Essential commands and patterns for daily DevOps work

---

## 🐧 Linux Commands

### File Operations
```bash
# Navigation
pwd                          # Print working directory
ls -lah                      # List files (long, all, human-readable)
cd /path/to/dir              # Change directory
cd ~                         # Go to home directory
cd -                         # Go to previous directory

# File Management
touch file.txt               # Create empty file
mkdir -p dir/subdir          # Create directory (with parents)
cp source dest               # Copy file
cp -r source/ dest/          # Copy directory recursively
mv old new                   # Move/rename file
rm file.txt                  # Remove file
rm -rf directory/            # Remove directory recursively (dangerous!)

# File Viewing
cat file.txt                 # Display entire file
less file.txt                # View file with pagination (q to quit)
head -n 20 file.txt          # First 20 lines
tail -n 20 file.txt          # Last 20 lines
tail -f file.txt             # Follow file (watch for changes)

# File Search
find /path -name "*.log"     # Find files by name
find /path -type f -size +100M  # Files larger than 100MB
find /path -mtime -7         # Modified in last 7 days
locate filename              # Fast search (uses database)

# Text Search & Processing
grep "error" file.txt        # Search for pattern
grep -r "error" /path/       # Recursive search
grep -i "error" file.txt     # Case-insensitive
grep -v "success" file.txt   # Invert match (exclude)
grep -c "error" file.txt     # Count matches

# Text Processing
sed 's/old/new/g' file.txt   # Replace text
awk '{print $1}' file.txt    # Print first column
cut -d',' -f1,3 file.csv     # Extract columns from CSV
sort file.txt                # Sort lines
uniq file.txt                # Remove duplicates
wc -l file.txt               # Count lines
```

### Permissions & Ownership
```bash
# Change Permissions
chmod 755 file.sh            # rwxr-xr-x
chmod 644 file.txt           # rw-r--r--
chmod +x script.sh           # Add execute permission
chmod -R 755 directory/      # Recursive

# Change Ownership
chown user:group file.txt    # Change owner and group
chown -R user:group dir/     # Recursive
sudo chown root:root file    # Change to root

# View Permissions
ls -l file.txt               # Long format shows permissions
stat file.txt                # Detailed file info
```

### Process Management
```bash
# View Processes
ps aux                       # All processes
ps aux | grep python         # Find Python processes
top                          # Interactive process viewer (q to quit)
htop                         # Better process viewer (if installed)

# Process Control
<command> &                  # Run in background
jobs                         # List background jobs
fg %1                        # Bring job 1 to foreground
bg %1                        # Resume job 1 in background
Ctrl+Z                       # Suspend current process

# Kill Processes  
kill PID                     # Graceful termination (SIGTERM)
kill -9 PID                  # Force kill (SIGKILL)
killall process_name         # Kill all processes by name
pkill -f pattern             # Kill by pattern match

# System Resources
free -h                      # Memory usage
df -h                        # Disk space
du -sh directory/            # Directory size
uptime                       # System uptime and load
```

### Networking
```bash
# Network Info
ip addr show                 # IP addresses
ifconfig                     # Network interfaces (older)
hostname                     # System hostname
hostname -I                  # All IP addresses

# Connectivity
ping google.com              # Test connectivity
ping -c 4 google.com         # Ping 4 times
curl https://api.example.com # HTTP request
wget https://file.com/file   # Download file
traceroute google.com        # Trace route to host

# Ports & Connections
netstat -tuln                # Listening ports
ss -tuln                     # Socket statistics (faster)
lsof -i :8080                # What's using port 8080
telnet localhost 5432        # Test TCP connection
nc -zv localhost 5432        # Test port (netcat)
```

### System Information
```bash
uname -a                     # System information
cat /etc/os-release          # OS version
whoami                       # Current user
id                           # User ID and groups
w                            # Who is logged in
last                         # Login history
```

---

## 🐳 Docker Commands

### Image Management
```bash
# Build Images
docker build -t myapp:v1 .                      # Build from Dockerfile
docker build -t myapp:v1 -f Dockerfile.prod .   # Use specific Dockerfile
docker build --no-cache -t myapp:v1 .           # Build without cache

# List & Inspect
docker images                                    # List images
docker images -a                                 # Include intermediate images
docker image ls --filter "dangling=true"        # Dangling images
docker inspect image:tag                         # Detailed image info
docker history image:tag                         # Image layers

# Tag & Push
docker tag myapp:v1 registry.com/myapp:v1       # Tag image
docker push registry.com/myapp:v1               # Push to registry
docker pull registry.com/myapp:v1               # Pull from registry

# Clean Up
docker rmi image:tag                             # Remove image
docker rmi $(docker images -q -f dangling=true) # Remove dangling images
docker image prune                               # Remove unused images
```

### Container Management
```bash
# Run Containers
docker run -d nginx                              # Run detached
docker run -p 8080:80 nginx                      # Port mapping
docker run -v /host:/container nginx             # Volume mount
docker run -e VAR=value nginx                    # Environment variable
docker run --name myapp nginx                    # Named container
docker run --rm nginx                            # Auto-remove on exit
docker run -it ubuntu bash                       # Interactive with terminal

# List & Inspect
docker ps                                        # Running containers
docker ps -a                                     # All containers
docker inspect container                         # Detailed info
docker stats                                     # Resource usage (live)
docker top container                             # Container processes

# Container Operations
docker start container                           # Start stopped container
docker stop container                            # Gracefully stop
docker restart container                         # Restart container
docker pause container                           # Pause processes
docker unpause container                         # Resume processes
docker kill container                            # Force stop

# Execute Commands
docker exec -it container bash                   # Interactive shell
docker exec container ls /app                    # Run command
docker cp file.txt container:/path               # Copy to container
docker cp container:/path/file.txt .             # Copy from container

# Logs
docker logs container                            # View logs
docker logs -f container                         # Follow logs (live)
docker logs --tail 100 container                 # Last 100 lines
docker logs --since 1h container                 # Last hour

# Clean Up
docker rm container                              # Remove container
docker rm -f container                           # Force remove (if running)
docker container prune                           # Remove stopped containers
```

### Networking
```bash
# Network Management
docker network ls                                # List networks
docker network create mynetwork                  # Create network
docker network inspect mynetwork                 # Network details
docker network connect mynetwork container       # Connect container
docker network disconnect mynetwork container    # Disconnect container
docker network rm mynetwork                      # Remove network
```

### Volumes
```bash
# Volume Management
docker volume ls                                 # List volumes
docker volume create myvolume                    # Create volume
docker volume inspect myvolume                   # Volume details
docker volume rm myvolume                        # Remove volume
docker volume prune                              # Remove unused volumes

# Use Volumes
docker run -v myvolume:/data nginx              # Named volume
docker run -v $(pwd):/app nginx                 # Bind mount
docker run --mount type=bind,src=$(pwd),dst=/app nginx  # Explicit
```

### Docker Compose
```bash
# Stack Management
docker-compose up                                # Start services
docker-compose up -d                             # Start detached
docker-compose up --build                        # Rebuild images
docker-compose down                              # Stop and remove
docker-compose down -v                           # Also remove volumes

# Service Operations
docker-compose start                             # Start stopped services
docker-compose stop                              # Stop services
docker-compose restart                           # Restart services
docker-compose pause                             # Pause services
docker-compose unpause                           # Unpause services

# Logs & Status
docker-compose ps                                # List services
docker-compose logs                              # All service logs
docker-compose logs -f app                       # Follow app logs
docker-compose logs --tail=50 app                # Last 50 lines

# Execute Commands
docker-compose exec app bash                     # Shell into service
docker-compose exec app python manage.py        # Run command
docker-compose run app pytest                    # Run one-off command

# Scale Services
docker-compose up -d --scale app=3               # Scale to 3 instances
```

### Cleanup Commands
```bash
# Nuclear Options (use with caution!)
docker system prune                              # Remove unused data
docker system prune -a                           # Remove all unused data
docker system prune -a --volumes                 # Include volumes
docker system df                                 # Docker disk usage
```

---

## ☸️ Kubernetes (kubectl) Commands

### Cluster & Context
```bash
# Cluster Info
kubectl cluster-info                             # Cluster endpoints
kubectl version                                  # Client & server version
kubectl get nodes                                # List nodes
kubectl describe node node-name                  # Node details
kubectl top nodes                                # Node resource usage

# Context Management
kubectl config view                              # View config
kubectl config get-contexts                      # List contexts
kubectl config current-context                   # Current context
kubectl config use-context context-name          # Switch context
kubectl config set-context --current --namespace=dev  # Set namespace
```

### Resource Management
```bash
# Get Resources
kubectl get pods                                 # Pods in current namespace
kubectl get pods -A                              # All namespaces
kubectl get pods -n namespace                    # Specific namespace
kubectl get pods -o wide                         # More details
kubectl get pods --watch                         # Watch for changes
kubectl get all                                  # All resources

# Describe Resources
kubectl describe pod pod-name                    # Pod details
kubectl describe deployment deployment-name      # Deployment details
kubectl describe service service-name            # Service details

# Create Resources
kubectl apply -f file.yaml                       # Create from file
kubectl apply -f directory/                      # Create from directory
kubectl create deployment nginx --image=nginx   # Quick deployment
kubectl expose deployment nginx --port=80        # Expose as service

# Update Resources
kubectl apply -f file.yaml                       # Update from file
kubectl set image deployment/app app=myapp:v2    # Update image
kubectl scale deployment app --replicas=5        # Scale manually
kubectl edit deployment app                      # Edit in editor
kubectl patch deployment app -p '{"spec":...}'   # Patch resource

# Delete Resources
kubectl delete -f file.yaml                      # Delete from file
kubectl delete pod pod-name                      # Delete pod
kubectl delete deployment deployment-name        # Delete deployment
kubectl delete all --all                         # Delete everything (careful!)
```

### Pods & Containers
```bash
# Pod Operations
kubectl run nginx --image=nginx                  # Quick pod
kubectl exec -it pod-name -- bash                # Shell into pod
kubectl exec -it pod-name -c container -- bash   # Specific container
kubectl cp file.txt pod-name:/path               # Copy to pod
kubectl cp pod-name:/path/file.txt .             # Copy from pod

# Logs
kubectl logs pod-name                            # Pod logs
kubectl logs -f pod-name                         # Follow logs
kubectl logs pod-name -c container-name          # Specific container
kubectl logs --previous pod-name                 # Previous container logs
kubectl logs --tail=100 pod-name                 # Last 100 lines
kubectl logs --since=1h pod-name                 # Last hour

# Port Forwarding
kubectl port-forward pod-name 8080:80            # Forward local port
kubectl port-forward svc/service-name 8080:80    # Forward to service
```

### Deployments & Scaling
```bash
# Deployment Management
kubectl create deployment app --image=myapp:v1   # Create deployment
kubectl scale deployment app --replicas=3        # Scale to 3 replicas
kubectl autoscale deployment app --min=2 --max=10 --cpu-percent=80  # HPA

# Rolling Updates
kubectl set image deployment/app app=myapp:v2    # Update image
kubectl rollout status deployment/app            # Watch rollout
kubectl rollout history deployment/app           # Rollout history
kubectl rollout undo deployment/app              # Rollback to previous
kubectl rollout undo deployment/app --to-revision=2  # Specific revision
kubectl rollout restart deployment/app           # Restart deployment
```

### ConfigMaps & Secrets
```bash
# ConfigMaps
kubectl create configmap app-config --from-file=config.json
kubectl create configmap app-config --from-literal=key=value
kubectl get configmaps                           # List ConfigMaps
kubectl describe configmap app-config            # ConfigMap details
kubectl edit configmap app-config                # Edit ConfigMap

# Secrets
kubectl create secret generic app-secret --from-literal=password=secret
kubectl create secret docker-registry regcred --docker-server=... 
kubectl get secrets                              # List secrets
kubectl describe secret app-secret               # Secret details (no values)
kubectl get secret app-secret -o yaml            # View secret (base64)
```

### Services & Networking
```bash
# Services
kubectl get services                             # List services
kubectl expose deployment app --port=80 --type=LoadBalancer
kubectl expose deployment app --port=80 --type=ClusterIP
kubectl expose deployment app --port=80 --type=NodePort

# Ingress
kubectl get ingress                              # List ingress rules
kubectl describe ingress ingress-name            # Ingress details
```

### Debugging & Troubleshooting
```bash
# Describe & Events
kubectl describe pod pod-name                    # Detailed pod info
kubectl get events --sort-by='.lastTimestamp'    # Recent events
kubectl get events --field-selector type=Warning # Warning events

# Debug Pod
kubectl debug pod-name -it --image=busybox       # Debug pod
kubectl run debug --rm -it --image=busybox -- sh # Temporary pod

# Resource Usage
kubectl top nodes                                # Node resource usage
kubectl top pods                                 # Pod resource usage
kubectl top pods -A --sort-by=memory             # Sort by memory

# API Resources
kubectl api-resources                            # All resource types
kubectl explain pod                              # Resource documentation
kubectl explain pod.spec.containers              # Specific field
```

### Namespaces
```bash
# Namespace Management
kubectl get namespaces                           # List namespaces
kubectl create namespace dev                     # Create namespace
kubectl delete namespace dev                     # Delete namespace
kubectl config set-context --current --namespace=dev  # Switch namespace
```

---

## 🔄 Git Commands

### Basic Operations
```bash
# Setup
git config --global user.name "Your Name"
git config --global user.email "email@example.com"
git config --list                                # View configuration

# Repository
git init                                         # Initialize repo
git clone https://github.com/user/repo.git      # Clone repo
git status                                       # Check status
git remote -v                                    # List remotes
git remote add origin url                        # Add remote

# Staging & Committing
git add file.txt                                 # Stage file
git add .                                        # Stage all changes
git add -p                                       # Interactive staging
git commit -m "message"                          # Commit with message
git commit -am "message"                         # Add and commit (tracked files)
git commit --amend                               # Amend last commit
```

### Branching
```bash
# Branch Management
git branch                                       # List branches
git branch feature-name                          # Create branch
git checkout feature-name                        # Switch branch
git checkout -b feature-name                     # Create and switch
git switch feature-name                          # Switch branch (newer)
git switch -c feature-name                       # Create and switch (newer)

# Merge & Rebase
git merge feature-name                           # Merge branch
git merge --no-ff feature-name                   # No fast-forward
git rebase main                                  # Rebase on main
git rebase -i HEAD~3                             # Interactive rebase (last 3)

# Delete Branches
git branch -d feature-name                       # Delete merged branch
git branch -D feature-name                       # Force delete
git push origin --delete feature-name            # Delete remote branch
```

### Remote Operations
```bash
# Fetch & Pull
git fetch                                        # Fetch all remotes
git fetch origin                                 # Fetch specific remote
git pull                                         # Fetch and merge
git pull --rebase                                # Fetch and rebase
git pull origin main                             # Pull specific branch

# Push
git push                                         # Push current branch
git push origin main                             # Push to specific branch
git push -u origin feature-name                  # Set upstream and push
git push --force                                 # Force push (dangerous!)
git push --force-with-lease                      # Safer force push
git push --tags                                  # Push tags
```

### View History
```bash
# Log
git log                                          # Commit history
git log --oneline                                # Compact log
git log --graph --oneline --all                  # Visual graph
git log -n 5                                     # Last 5 commits
git log --author="Name"                          # Filter by author
git log --since="2 weeks ago"                    # Time filter
git log --grep="bug"                             # Search commit messages
git log -- file.txt                              # File history

# Diff
git diff                                         # Unstaged changes
git diff --staged                                # Staged changes
git diff branch1..branch2                        # Compare branches
git diff commit1 commit2                         # Compare commits
git show commit-hash                             # Show commit details
```

### Undo Changes
```bash
# Unstage
git reset HEAD file.txt                          # Unstage file
git restore --staged file.txt                    # Unstage (newer)

# Discard Changes
git checkout -- file.txt                         # Discard changes
git restore file.txt                             # Discard changes (newer)
git clean -fd                                    # Remove untracked files

# Reset Commits
git reset --soft HEAD~1                          # Undo commit, keep changes
git reset --mixed HEAD~1                         # Undo commit and staging
git reset --hard HEAD~1                          # Undo commit, discard changes
git revert commit-hash                           # Create revert commit

# Recover Lost Commits
git reflog                                       # View reference log
git reset --hard commit-hash                     # Restore to commit
```

### Stash
```bash
# Stash Changes
git stash                                        # Stash changes
git stash save "message"                         # Stash with message
git stash -u                                     # Include untracked files
git stash list                                   # List stashes
git stash show                                   # Show latest stash
git stash apply                                  # Apply stash (keep it)
git stash pop                                    # Apply and remove stash
git stash drop                                   # Delete stash
git stash clear                                  # Delete all stashes
```

### Advanced
```bash
# Cherry Pick
git cherry-pick commit-hash                      # Apply specific commit

# Bisect (Find Bug)
git bisect start                                 # Start bisect
git bisect bad                                   # Mark current as bad
git bisect good commit-hash                      # Mark commit as good
git bisect reset                                 # End bisect

# Tags
git tag                                          # List tags
git tag v1.0.0                                   # Create tag
git tag -a v1.0.0 -m "Version 1.0"              # Annotated tag
git push origin v1.0.0                           # Push tag
git push origin --tags                           # Push all tags
```

---

## 🎯 Quick Troubleshooting

### Docker Container Won't Start
```bash
1. docker logs container-name                    # Check logs
2. docker inspect container-name                 # Check configuration
3. docker exec -it container sh                  # If running, shell in
4. docker run --rm -it image sh                  # Test image directly
```

### Kubernetes Pod Issues
```bash
1. kubectl describe pod pod-name                 # Check events
2. kubectl logs pod-name                         # Check logs
3. kubectl logs pod-name --previous              # Check previous logs
4. kubectl get events --sort-by='.lastTimestamp' # Recent events
5. kubectl exec -it pod-name -- sh               # Shell into pod
```

### Can't Connect to Service
```bash
# Test from another pod
kubectl run test --rm -it --image=busybox -- sh
wget -O- http://service-name:port
```

---

**Pro Tip**: Create aliases for frequently used commands in your `~/.bashrc` or `~/.zshrc`:

```bash
alias k='kubectl'
alias kgp='kubectl get pods'
alias kgs='kubectl get services'
alias kl='kubectl logs -f'
alias kx='kubectl exec -it'
alias dc='docker-compose'
alias dcu='docker-compose up -d'
alias dcd='docker-compose down'
alias dps='docker ps'
alias dlog='docker logs -f'
```

Add to your shell config and run: `source ~/.bashrc`
