# Task 7: GitOps-Based Kubernetes Deployment (Polling App)

### Task
- **Repo** k8s-gitops-demo
- **Branches** → dev (test cluster), prod (production cluster)
- Jenkins pipeline applies manifests based on branch
- Deploy "polling-app" accordingly
- **OUTPUT** → Jenkins pipeline deploys to correct environment


# OUTPUT

### Start minikube
![minikube start](image.png)

### Namespace creation for dev and prod
![dev/prod creation](image-1.png)

### Build & deploy dev bransh
![build docker dev](image-2.png)

### Build & deploy prod branch
![build docker prod](image-3.png)

### manifests applied 
![dev and prod kubernetes apply and get pods](image-4.png)

### Successful jenkins build
![successful jenkins build](image-5.png)

### Basic app
![app - basic](image-6.png)

### NAME: Boda Trisha
### PRN: 22070122046
### DevOps Lab 1