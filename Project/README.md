# 📰 NewsFeed App

The **NewsFeed App** is a lightweight Flask-based web application that displays a list of trending news headlines. It’s containerized using Docker and deployable to a local Kubernetes cluster (like Minikube or Docker Desktop).

---

## 👨‍💻 Author

**Abhishek Rajput**
**PRN: 22070122007**

---

## 🧾 Example Output

![NewsFeed UI Screenshot](output.png)

---

## 🚀 Features

* Simple Flask web interface
* Responsive and minimal design
* Containerized using Docker
* Kubernetes-ready (NodePort or LoadBalancer)
* Health checks and resource limits for production readiness

---

## 📁 Project Structure

```
newsfeed-app/
│
│---├── app.py
    ├── requirements.txt
    ├── Dockerfile
    ├── templates/
    │   └── index.html
├── deployment.yaml
└── service.yaml
└── output.png

```

---

## 🧠 How It Works

* The Flask app (`app.py`) serves an HTML page showing sample news headlines.
* The app runs on port **5000** inside the container.
* Kubernetes exposes the app using either **NodePort (30007)** or **LoadBalancer**.

---

## ⚙️ Setup & Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/Abhishek-2502/newsfeed-app.git
cd newsfeed-app
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Flask app

```bash
python app.py
```

Then open: 👉 [http://localhost:5000](http://localhost:5000)

---

## 🐳 Docker Setup

### Build Image

```bash
docker build -t newsfeed-app:latest .
```

### Run Container

```bash
docker run -p 5000:5000 newsfeed-app
```

Access: [http://localhost:5000](http://localhost:5000)

---

## ☸️ Kubernetes Deployment

### 1. Build image for local Minikube

If using **Minikube**:

```bash
eval $(minikube docker-env)
docker build -t newsfeed-app:latest .
```

### 2. Apply manifests

```bash
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
```

### 3. Access the app

```bash
minikube service newsfeed-app-service
```

Then open:

```
http://192.168.49.2:5000
```

---

## 🔍 Tech Stack

* **Backend:** Python (Flask)
* **Frontend:** HTML, CSS (Jinja2 Templates)
* **Containerization:** Docker
* **Orchestration:** Kubernetes

---

## 🧩 Kubernetes Resources Used

| Resource   | File              | Description                     |
| ---------- | ----------------- | ------------------------------- |
| Deployment | `deployment.yaml` | Deploys 2 replicas of the app   |
| Service    | `service.yaml`    | Exposes app on NodePort `30007` |

---


