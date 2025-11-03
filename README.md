# 🧩 Jenkins Multibranch Parallel Pipeline

This project demonstrates how to set up a **Jenkins Multibranch Pipeline** that automatically detects multiple branches from a GitHub repository and runs **parallel stages** (Build, Test, Deploy) for each branch.

---

## 🚀 Project Overview

### 🎯 Objective
To automate CI/CD using **Jenkins Multibranch Pipeline**, where each branch (feature-login, feature-payment) runs its own pipeline with **parallel execution** of stages.

---

## 🏗️ Repository Structure

```
jenkins-parallel-pipeline/
├── feature-login/
│   └── Jenkinsfile
└── feature-payment/
    └── Jenkinsfile
```

Each branch contains its own `Jenkinsfile` defining the parallel stages.

---

---

## 🪜 Step-by-Step Setup

### **1️⃣ Create GitHub Repository**
- Repository Name: `jenkins-parallel-pipeline`
- Create two branches:
  - `feature-login`
  - `feature-payment`
- Add the above `Jenkinsfile` to both branches

---

### **2️⃣ Configure Jenkins**
1. Go to **Jenkins Dashboard → New Item**
2. Select **Multibranch Pipeline**
3. Name it `jenkins-parallel-pipeline`
4. Under **Branch Sources**, add your GitHub repository URL
5. Click **Save and Scan Repository**

Jenkins will automatically detect both branches.

---

### **3️⃣ Push Code from Local Machine**

```bash
git init
git remote add origin https://github.com/goyalxatul/jenkins-parallel-pipeline.git

git checkout -b feature-login
git add .
git commit -m "Add Jenkinsfile for feature-login"
git push origin feature-login

git checkout -b feature-payment
git add .
git commit -m "Add Jenkinsfile for feature-payment"
git push origin feature-payment
```

---

### **4️⃣ Jenkins Build Flow**
Once Jenkins scans your repository, it creates two separate pipelines:
- `feature-login`
- `feature-payment`

Each pipeline runs **parallel stages** (Build, Test, Deploy).

---

## 🖥️ Jenkins Dashboard View

Below is an example of how the Multibranch Pipeline appears in Jenkins:

![main pipeline ](/main.png)
![feature login](/feature-login.png)
![feature payment](/feature-payment.png)
![feature login dashboard](/feature-login-dashboard.png)
![feature payment dashboard](/feature-payment-dashboard.png)

Each branch has its own build history and parallel stage view.

---

## 🔁 Flowchart of Process

```mermaid
flowchart TD
    A[GitHub Repository] --> B[feature-login Branch]
    A --> C[feature-payment Branch]
    B --> D[Jenkinsfile: Build | Test | Deploy (Parallel)]
    C --> E[Jenkinsfile: Build | Test | Deploy (Parallel)]
    D --> F[Jenkins Multibranch Pipeline]
    E --> F
    F --> G[Parallel Stage Execution]
    G --> H[Build Success ✅]
```

---

## 🧠 Summary

| Step | Description |
|------|--------------|
| 1 | Create GitHub repo & branches |
| 2 | Add Jenkinsfile in each branch |
| 3 | Configure Multibranch Pipeline in Jenkins |
| 4 | Push code and let Jenkins auto-detect branches |
| 5 | Run builds and view parallel execution |

---

## 🧾 Result
✅ Jenkins automatically detected both branches  
✅ Each branch ran its own pipeline  
✅ Each pipeline executed **parallel stages (Build, Test, Deploy)**  
✅ Dashboard displayed concurrent builds successfully  

---

## 🧑‍💻 Author
**Atul Goyal**  
📧 [atulxgoyal@gmail.com](mailto:atulxgoyal@gmail.com)

---

### 📘 License
This project is licensed under the MIT License.
