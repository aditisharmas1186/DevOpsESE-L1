# Microservices Newsfeed Application - Kubernetes Deployment

## Task Description

**Task 6: Simple Deployment and Service Creation (App: newsfeed-app)**

Create a microservices-based newsfeed application with:
- Backend Service: Flask REST API serving news data via /api/news endpoint
- Frontend Service: Static web interface consuming backend API
- Kubernetes Setup: Deploy both services with proper deployments and services
- Port Configuration: 
  - Frontend: NodePort 30007
  - Backend: NodePort 30009
- High Availability: 2 replicas for each service
- Output: Fully functional newsfeed accessible via browser

---

## Implementation Summary

This project implements a microservices architecture on Kubernetes with:

1. Backend Service: Python Flask REST API that provides news data through RESTful endpoints
2. Frontend Service: Python HTTP server serving static HTML that fetches data from backend
3. Separate Deployments: Independent scaling and deployment for each service
4. NodePort Services: External access to both frontend UI and backend API
5. Load Balancing: Traffic distributed across multiple pod replicas
6. Container Orchestration: Kubernetes manages pod lifecycle, scaling, and health checks

Key Technologies: Python, Flask, Docker, Kubernetes, Minikube

---

## Architecture Flowchart

```
┌──────────────────────────────────────────────────────────────────┐
│                          User Browser                             │
│                      http://minikube-ip:30007                     │
└────────────────────────┬─────────────────────────────────────────┘
                         │
                         │ 1. Request Frontend
                         ▼
         ┌───────────────────────────────────────┐
         │    Frontend Service (NodePort 30007)  │
         │         Type: NodePort                │
         │         Port: 8080 → 30007            │
         └────────────────┬──────────────────────┘
                          │
                          │ 2. Route to Pod
                          ▼
         ┌────────────────────────────────────────┐
         │   Frontend Deployment (2 replicas)     │
         │                                        │
         │   ┌─────────────┐  ┌─────────────┐   │
         │   │   Pod 1     │  │   Pod 2     │   │
         │   │  Port 8080  │  │  Port 8080  │   │
         │   │  HTML/CSS/JS│  │  HTML/CSS/JS│   │
         │   └─────────────┘  └─────────────┘   │
         └────────────────────────────────────────┘
                          │
                          │ 3. Serve HTML
                          ▼
         ┌────────────────────────────────────────┐
         │         Browser renders page           │
         │   JavaScript makes API calls           │
         └────────────────┬───────────────────────┘
                          │
                          │ 4. API Request (/api/news)
                          │    http://minikube-ip:30009
                          ▼
         ┌───────────────────────────────────────┐
         │    Backend Service (NodePort 30009)   │
         │         Type: NodePort                │
         │         Port: 5000 → 30009            │
         └────────────────┬──────────────────────┘
                          │
                          │ 5. Route to Pod
                          ▼
         ┌────────────────────────────────────────┐
         │    Backend Deployment (2 replicas)     │
         │                                        │
         │   ┌─────────────┐  ┌─────────────┐   │
         │   │   Pod 1     │  │   Pod 2     │   │
         │   │  Port 5000  │  │  Port 5000  │   │
         │   │  Flask API  │  │  Flask API  │   │
         │   └─────────────┘  └─────────────┘   │
         └────────────────────────────────────────┘
                          │
                          │ 6. Return JSON data
                          ▼
         ┌────────────────────────────────────────┐
         │   Browser receives JSON & updates UI   │
         └────────────────────────────────────────┘
```

---

## How to Run the Project

### Step 1: Navigate to Project Directory

```bash
cd k8s-basic-deploy
```

---

### Step 2: Start Minikube

```bash
minikube start

minikube status
```

---

### Step 3: Build Docker Images

```bash
docker build -t newsfeed-backend:latest -f backend.Dockerfile .

docker build -t newsfeed-frontend:v2 -f frontend.Dockerfile .

docker images | grep newsfeed
```

---

### Step 4: Load Images into Minikube

```bash
minikube image load newsfeed-backend:latest

minikube image load newsfeed-frontend:v2

minikube image ls | grep newsfeed
```

---

### Step 5: Deploy Backend

```bash
kubectl apply -f backend-deployment.yaml

kubectl apply -f backend-service.yaml

kubectl get pods -l app=newsfeed-backend
```

---

### Step 6: Deploy Frontend

```bash
kubectl apply -f frontend-deployment.yaml

kubectl apply -f frontend-service.yaml

kubectl get pods -l app=newsfeed-frontend
```

---

### Step 7: Verify Deployment

```bash
kubectl get pods

kubectl get svc
```

---

### Step 8: Access the Application

```bash
minikube ip
```

Open in browser:
```
http://<minikube-ip>:30007

Example: http://192.168.49.2:30007
```

Alternative method:
```bash
minikube service frontend-service
```

---

## Verification Commands

### Check Deployment Status

```bash
kubectl get deployments

kubectl describe deployment newsfeed-backend

kubectl rollout status deployment/newsfeed-backend
```

### Check Pod Logs

```bash
kubectl logs -l app=newsfeed-backend

kubectl logs -l app=newsfeed-frontend

kubectl logs -f <pod-name>
```

### Test Backend API

```bash
MINIKUBE_IP=$(minikube ip)

curl http://$MINIKUBE_IP:30009/api/health

curl http://$MINIKUBE_IP:30009/api/news
```

---