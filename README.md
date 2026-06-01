# Inventory & Order Management System

Full-stack production-ready assessment project using React, FastAPI, PostgreSQL, Docker, and Docker Compose.

## Features
- Product CRUD with unique SKU
- Customer CRUD with unique email
- Order creation with automatic total calculation
- Inventory validation and automatic stock deduction
- Dashboard summary: products, customers, orders, low-stock products
- Responsive React UI
- Dockerized frontend, backend, and PostgreSQL database

## Tech Stack
- Frontend: React + Vite
- Backend: Python FastAPI
- Database: PostgreSQL
- ORM: SQLAlchemy
- Containerization: Docker + Docker Compose

## Run Locally With Docker Compose
```bash
git clone <your-repo-url>
cd inventory_order_system
docker compose up --build
```

Open:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- Swagger API Docs: http://localhost:8000/docs

## API Endpoints
### Products
- POST `/products`
- GET `/products`
- GET `/products/{id}`
- PUT `/products/{id}`
- DELETE `/products/{id}`

### Customers
- POST `/customers`
- GET `/customers`
- GET `/customers/{id}`
- DELETE `/customers/{id}`

### Orders
- POST `/orders`
- GET `/orders`
- GET `/orders/{id}`
- DELETE `/orders/{id}`

### Dashboard
- GET `/dashboard`

## Docker Hub Backend Image
Build and push:
```bash
cd backend
docker build -t <dockerhub-username>/inventory-backend:latest .
docker login
docker push <dockerhub-username>/inventory-backend:latest
```

## Backend Deployment on Render
1. Push code to GitHub.
2. Create PostgreSQL database on Render.
3. Create a Web Service for backend.
4. Root directory: `backend`.
5. Add environment variables:
   - `DATABASE_URL=<render-postgres-external-or-internal-url>`
   - `CORS_ORIGINS=<your-vercel-or-netlify-frontend-url>`
6. Start command:
```bash
uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

## Frontend Deployment on Vercel or Netlify
1. Root directory: `frontend`.
2. Build command:
```bash
npm run build
```
3. Output directory:
```bash
dist
```
4. Add environment variable:
```bash
VITE_API_URL=<your-live-backend-api-url>
```

## Submission Checklist
- GitHub repository link
- Docker Hub backend image link
- Live frontend URL
- Live backend API URL
