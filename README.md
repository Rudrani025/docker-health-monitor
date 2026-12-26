
# 🐳 Docker Health Monitor

<p align="center">
  <b>A Containerized Application with Automated Health Monitoring</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Docker-Containerization-2496ED?logo=docker&logoColor=white" />
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Flask-Framework-black?logo=flask" />
  <img src="https://img.shields.io/badge/Docker_Compose-Orchestration-2496ED?logo=docker" />
  <img src="https://img.shields.io/badge/Status-Active-success" />
</p>

---

## 📌 Overview

**Docker Health Monitor** is a containerized Flask application designed to demonstrate application health monitoring using Docker and Docker Compose.

The project implements automated health checks, container restart policies, and REST API endpoints to monitor application availability and container information.

It demonstrates practical containerization and DevOps concepts used in modern application deployment environments.

## ✨ Key Features

- 🐳 **Docker Containerization** – Package and run the application in an isolated container.
- ⚙️ **Docker Compose** – Simplified application deployment and management.
- ❤️ **Automated Health Checks** – Monitor application health through a dedicated endpoint.
- 🔄 **Restart Policies** – Automatically restart containers when required.
- 📊 **Application Monitoring** – Retrieve application status and runtime information.
- 🌐 **REST API Endpoints** – Expose health and application information through HTTP.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| Flask | REST API framework |
| Docker | Containerization |
| Docker Compose | Container orchestration |
| Linux | Deployment environment |
| Git & GitHub | Version control |

## 📁 Project Structure

```text
docker-health-monitor/
│
├── app/
│   └── app.py
│
├── Dockerfile
│
├── docker-compose.yml
│
└── README.md
```

## 🚀 Getting Started

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/docker-health-monitor.git

cd docker-health-monitor
```

### 2️⃣ Build and Start the Application

```bash
docker compose up -d --build
```

### 3️⃣ Verify Container Status

```bash
docker compose ps
```

### 4️⃣ View Application Logs

```bash
docker compose logs -f
```

### 5️⃣ Stop the Application

```bash
docker compose down
```

## 🔍 API Endpoints

| Endpoint | Description |
|---|---|
| `/` | Displays application status |
| `/health` | Returns application health status |
| `/info` | Returns application and hostname information |

### 🧪 Test the Endpoints

```bash
curl http://localhost:5000/
curl http://localhost:5000/health
curl http://localhost:5000/info
```

## ❤️ Health Monitoring

Docker Compose is configured with an automated health check that periodically sends requests to the `/health` endpoint.

**Health Check Configuration:**

- ⏱️ Interval: 30 seconds
- ⌛ Timeout: 10 seconds
- 🔁 Retries: 3
- 🚀 Start Period: 10 seconds

Container health can be inspected using:

```bash
docker inspect --format='{{.State.Health.Status}}' docker-health-monitor
```

## 🏗️ Architecture

```text
       Developer
           |
           v
        GitHub
           |
           v
      Dockerfile
           |
           v
     Docker Compose
           |
           v
    Flask Application
           |
     +-----+------+
     |            |
     v            v
  API Routes   Health Check
     |            |
     v            v
  HTTP Response  Container
                 Health Status
```

## 🎯 Learning Outcomes

Through this project, the following DevOps concepts are demonstrated:

- Containerizing Python applications.
- Building custom Docker images.
- Managing containers using Docker Compose.
- Implementing automated health checks.
- Configuring container restart policies.
- Monitoring application availability.
- Working with REST API endpoints.

## 🔮 Future Improvements

- [ ] Implement GitHub Actions CI/CD pipeline.
- [ ] Add Docker image vulnerability scanning.
- [ ] Integrate Prometheus and Grafana monitoring.
- [ ] Implement structured application logging.
- [ ] Publish Docker images to Docker Hub.

## 👨‍💻 Author

**RUDRANI GAWANDE**

Cloud & DevOps Enthusiast

---

<p align="center">
  ⭐ If you find this project useful, consider giving it a star!
</p>

<p align="center">
  <b>Built with ❤️ and Docker</b>
</p>
