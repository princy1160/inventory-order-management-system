# 📦 Inventory & Order Management System

A full-stack **Inventory & Order Management System** built using **React, FastAPI, PostgreSQL, and Docker**.
This project helps manage **products, customers, and orders** while maintaining inventory automatically through stock tracking and order validation.

---

# 🚀 Features

✅ Product CRUD with unique SKU validation
✅ Customer CRUD with unique email validation
✅ Order creation with automatic total calculation
✅ Inventory validation with automatic stock deduction
✅ Dashboard summary for products, customers, orders, and low-stock items
✅ Responsive React frontend
✅ Dockerized backend and PostgreSQL setup

---

# 🛠 Tech Stack

| Layer            | Technology              |
| ---------------- | ----------------------- |
| Frontend         | React + Vite            |
| Backend          | FastAPI (Python)        |
| Database         | PostgreSQL              |
| ORM              | SQLAlchemy              |
| Containerization | Docker & Docker Compose |

---

# 🌐 Live Deployment

## Frontend (Vercel)

🔗 https://inventory-order-frontend-fde9nx8v3-princy-patwas-projects.vercel.app/

## Backend API (Render)

🔗 https://inventory-order-management-system-5fi9.onrender.com

## Docker Hub Backend Image

🔗 https://hub.docker.com/repository/docker/princy456/inventory-backend/general

---

# ⚙️ Run Locally Using Docker

## 1. Clone Repository

```bash
git clone https://github.com/princy1160/inventory-order-management-system.git
```

## 2. Move to Project Folder

```bash
cd inventory_order_system
```

## 3. Start Docker Containers

```bash
docker compose up --build
```

---

# 📍 Local URLs

## Frontend

```bash
http://localhost:3000
```

## Backend API

```bash
http://localhost:8000
```

## Swagger Documentation

```bash
http://localhost:8000/docs
```

---

# 📌 API Endpoints

## Products

* POST /products
* GET /products
* GET /products/{id}
* PUT /products/{id}
* DELETE /products/{id}

## Customers

* POST /customers
* GET /customers
* GET /customers/{id}
* DELETE /customers/{id}

## Orders

* POST /orders
* GET /orders
* GET /orders/{id}
* DELETE /orders/{id}

## Dashboard

* GET /dashboard

---

# 🐳 Docker Setup

## Build Backend Image

```bash
cd backend
docker build -t princy456/inventory-backend:v1 .
```

## Login to Docker Hub

```bash
docker login
```

## Push Image

```bash
docker push princy456/inventory-backend:v1
```

---

# ☁️ Backend Deployment (Render)

Backend is deployed on **Render** using FastAPI and PostgreSQL.

## Configuration

### Root Directory

```bash
backend
```

### Environment Variables

```bash
DATABASE_URL=<postgres-url>
CORS_ORIGINS=<frontend-url>
```

### Start Command

```bash
uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

---

# ▲ Frontend Deployment (Vercel)

Frontend is deployed on **Vercel**.

## Configuration

### Root Directory

```bash
frontend
```

### Build Command

```bash
npm run build
```

### Output Directory

```bash
dist
```

### Environment Variable

```bash
VITE_API_URL=https://inventory-order-management-system-5fi9.onrender.com
```

---

# 📎 Submission Links

## GitHub Repository

🔗 https://github.com/princy1160/inventory-order-management-system

## Docker Hub Backend Image

🔗 https://hub.docker.com/repository/docker/princy456/inventory-backend/general

## Frontend Hosted URL

🔗 https://inventory-order-frontend-fde9nx8v3-princy-patwas-projects.vercel.app/

## Backend Hosted URL

🔗 https://inventory-order-management-system-5fi9.onrender.com

---

# 👩‍💻 Author

**Princy Patwa**
B.Tech CSE | Full Stack & AI Enthusiast
MANIT / NIT Bhopal
