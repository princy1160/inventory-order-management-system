#Inventory & Order Management System

A full-stack Inventory and Order Management System built using React, FastAPI, PostgreSQL, and Docker. The project allows users to manage products, customers, and orders with real-time inventory tracking and a simple responsive dashboard.

#Features
Product management with unique SKU validation
Customer management with unique email validation
Order creation with automatic total calculation
Inventory validation with automatic stock deduction
Dashboard with product, customer, order, and low-stock summary
Responsive frontend UI
Dockerized backend and database setup

#Tech Stack

Frontend: React + Vite
Backend: FastAPI (Python)
Database: PostgreSQL
ORM: SQLAlchemy
Containerization: Docker & Docker Compose

#Live Deployment
Frontend (Vercel)

https://inventory-order-frontend-fde9nx8v3-princy-patwas-projects.vercel.app/

Backend API (Render)

https://inventory-order-management-system-5fi9.onrender.com

Database

PostgreSQL hosted on Render.

Docker Hub Backend Image

https://hub.docker.com/repository/docker/princy456/inventory-backend/general

Run Locally Using Docker

Clone the repository:

git clone https://github.com/princy1160/inventory-order-management-system.git

Move to project folder:

cd inventory_order_system

Run Docker Compose:

docker compose up --build

Application URLs:

Frontend:

http://localhost:3000

Backend API:

http://localhost:8000

Swagger Docs:

http://localhost:8000/docs
API Endpoints
Products
POST /products
GET /products
GET /products/{id}
PUT /products/{id}
DELETE /products/{id}
Customers
POST /customers
GET /customers
GET /customers/{id}
DELETE /customers/{id}
Orders
POST /orders
GET /orders
GET /orders/{id}
DELETE /orders/{id}
Dashboard
GET /dashboard
Backend Deployment (Render)

Backend was deployed on Render using FastAPI and PostgreSQL.

Configuration used:

Root Directory: backend

Environment Variables:

DATABASE_URL=<postgres-url>
CORS_ORIGINS=<frontend-url>

Start Command:

uvicorn app.main:app --host 0.0.0.0 --port $PORT
Frontend Deployment (Vercel)

Frontend was deployed on Vercel.

Configuration used:

Root Directory: frontend

Build Command:

npm run build

Output Directory:

dist

Environment Variable:

VITE_API_URL=https://inventory-order-management-system-5fi9.onrender.com
Submission Links

GitHub Repository:
https://github.com/princy1160/inventory-order-management-system

Docker Hub Backend Image:
https://hub.docker.com/repository/docker/princy456/inventory-backend/general

Frontend Hosted URL:
https://inventory-order-frontend-fde9nx8v3-princy-patwas-projects.vercel.app/

Backend Hosted URL:
https://inventory-order-management-system-5fi9.onrender.com
