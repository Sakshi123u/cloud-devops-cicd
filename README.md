# Cloud DevOps CI/CD Project 🚀

## 📌 Project Overview

This project demonstrates the implementation of an automated **CI/CD (Continuous Integration and Continuous Deployment) pipeline** for a Python Flask web application using Docker, GitHub Actions, Docker Hub, and AWS EC2.

The main objective is to automate the process of testing, building, publishing, and deploying a Flask application whenever new code is pushed to the GitHub repository.

The application is containerized using Docker and deployed on an AWS EC2 Ubuntu instance.

## 🎯 Project Objectives

- Develop a web application using Python Flask.
- Containerize the application using Docker.
- Automate application testing using GitHub Actions.
- Build and publish Docker images to Docker Hub.
- Deploy the latest Docker image to AWS EC2.
- Implement an automated CI/CD pipeline to reduce manual deployment efforts.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Flask | Web framework |
| Pytest | Automated testing |
| Docker | Application containerization |
| Git & GitHub | Version control and source code management |
| GitHub Actions | CI/CD automation |
| Docker Hub | Docker image registry |
| AWS EC2 | Cloud deployment |
| Ubuntu | EC2 operating system |
| Gunicorn | Production WSGI server |

## 🏗️ CI/CD Architecture

The project follows this automated workflow:

1. **GitHub Repository:** Developer pushes application code to the main branch.
2. **GitHub Actions:** Automatically triggers the CI/CD workflow.
3. **Automated Testing:** Pytest executes test cases to validate the Flask application.
4. **Docker Build:** GitHub Actions builds a Docker image.
5. **Docker Hub:** The image is published to Docker Hub with `latest` and commit SHA tags.
6. **AWS EC2 Deployment:** GitHub Actions connects securely to EC2 using SSH.
7. **Container Deployment:** EC2 pulls the latest Docker image and restarts the Flask application.

## 🔄 CI/CD Pipeline Workflow

```text
Developer
    |
    v
GitHub Repository
    |
    v
GitHub Actions
    |
    v
Run Automated Tests
    |
    v
Build Docker Image
    |
    v
Push Image to Docker Hub
    |
    v
Connect to AWS EC2 using SSH
    |
    v
Pull Latest Docker Image
    |
    v
Restart Docker Container
    |
    v
Flask Application Running
```

## 📂 Project Structure

```text
cloud-devops-cicd/
│
├── app.py
├── test_app.py
├── requirements.txt
├── Dockerfile
├── README.md
│
└── .github/
    └── workflows/
        └── ci.yml
```

## ⚙️ Application Features

- Flask-based web application.
- Homepage displaying project information.
- Health-check endpoint (`/health`).
- Docker-based application deployment.
- Automated testing using Pytest.
- Automated Docker image publishing.
- Automated deployment to AWS EC2.

## 🚀 Application Endpoints

| Endpoint | Description |
|---|---|
| `/` | Displays the application homepage |
| `/health` | Returns application health status in JSON format |

Example health-check response:

```json
{
  "status": "healthy",
  "application": "Cloud DevOps CI/CD"
}
```

## 🐳 Run the Application Locally

### 1. Clone the repository

```bash
git clone https://github.com/Sakshi123u/cloud-devops-cicd.git
cd cloud-devops-cicd
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the application

```bash
python app.py
```

Open:

```text
http://localhost:5000
```

## 🐳 Run Using Docker

### Build the Docker image

```bash
docker build -t cloud-devops-app .
```

### Run the container

```bash
docker run -d -p 5000:5000 --name cloud-devops-container cloud-devops-app
```

Open:

```text
http://localhost:5000
```

## ☁️ AWS EC2 Deployment

The application is deployed on an Ubuntu-based AWS EC2 instance.

Docker Hub Repository:

https://hub.docker.com/r/sakshi123u/cloud-devops-app

The EC2 instance pulls the latest Docker image and runs the Flask application on port 5000.

## 🔐 Security

- Docker Hub credentials are stored using GitHub Repository Secrets.
- EC2 SSH private key is securely stored in GitHub Secrets.
- Sensitive credentials are not hardcoded in the source code.
- AWS Security Groups control inbound network access.

## 📈 Key Learning Outcomes

- Understanding CI/CD pipeline implementation.
- Hands-on experience with Docker containerization.
- Automating testing and deployment using GitHub Actions.
- Managing Docker images using Docker Hub.
- Deploying containerized applications on AWS EC2.
- Understanding SSH-based remote deployment.
- Working with cloud infrastructure and DevOps automation.

## 🔮 Future Enhancements

- Implement Docker Compose for multi-container deployment.
- Configure Nginx as a reverse proxy.
- Enable HTTPS using SSL certificates.
- Add monitoring and logging.
- Implement deployment health checks and automatic rollback.
- Introduce zero-downtime deployment.

## 👩‍💻 Author

**Sakshi Pandharkar**

GitHub: https://github.com/Sakshi123u

---

⭐ If you find this project useful, consider giving the repository a star!

**Project:** Cloud DevOps CI/CD Automation using GitHub Actions, Docker, Docker Hub and AWS EC2.
