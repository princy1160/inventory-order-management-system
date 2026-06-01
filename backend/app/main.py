from decimal import Decimal
import os
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session, joinedload
from sqlalchemy.exc import IntegrityError
from .database import Base, engine, get_db
from . import models, schemas

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Inventory & Order Management API")
origins = os.getenv("CORS_ORIGINS", "http://localhost:5173,http://localhost:3000").split(",")
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

@app.get("/")
def root():
    return {"message": "Inventory API running"}

@app.post("/products", response_model=schemas.ProductOut, status_code=status.HTTP_201_CREATED)
def create_product(payload: schemas.ProductCreate, db: Session = Depends(get_db)):
    product = models.Product(**payload.model_dump())
    db.add(product)
    try:
        db.commit(); db.refresh(product)
    except IntegrityError:
        db.rollback(); raise HTTPException(409, "Product SKU already exists")
    return product

@app.get("/products", response_model=list[schemas.ProductOut])
def get_products(db: Session = Depends(get_db)):
    return db.query(models.Product).order_by(models.Product.id.desc()).all()

@app.get("/products/{product_id}", response_model=schemas.ProductOut)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = db.get(models.Product, product_id)
    if not product: raise HTTPException(404, "Product not found")
    return product

@app.put("/products/{product_id}", response_model=schemas.ProductOut)
def update_product(product_id: int, payload: schemas.ProductUpdate, db: Session = Depends(get_db)):
    product = db.get(models.Product, product_id)
    if not product: raise HTTPException(404, "Product not found")
    for k, v in payload.model_dump().items(): setattr(product, k, v)
    try:
        db.commit(); db.refresh(product)
    except IntegrityError:
        db.rollback(); raise HTTPException(409, "Product SKU already exists")
    return product

@app.delete("/products/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = db.get(models.Product, product_id)
    if not product: raise HTTPException(404, "Product not found")
    db.delete(product); db.commit()

@app.post("/customers", response_model=schemas.CustomerOut, status_code=status.HTTP_201_CREATED)
def create_customer(payload: schemas.CustomerCreate, db: Session = Depends(get_db)):
    customer = models.Customer(**payload.model_dump())
    db.add(customer)
    try:
        db.commit(); db.refresh(customer)
    except IntegrityError:
        db.rollback(); raise HTTPException(409, "Customer email already exists")
    return customer

@app.get("/customers", response_model=list[schemas.CustomerOut])
def get_customers(db: Session = Depends(get_db)):
    return db.query(models.Customer).order_by(models.Customer.id.desc()).all()

@app.get("/customers/{customer_id}", response_model=schemas.CustomerOut)
def get_customer(customer_id: int, db: Session = Depends(get_db)):
    customer = db.get(models.Customer, customer_id)
    if not customer: raise HTTPException(404, "Customer not found")
    return customer

@app.delete("/customers/{customer_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_customer(customer_id: int, db: Session = Depends(get_db)):
    customer = db.get(models.Customer, customer_id)
    if not customer: raise HTTPException(404, "Customer not found")
    db.delete(customer); db.commit()

@app.post("/orders", response_model=schemas.OrderOut, status_code=status.HTTP_201_CREATED)
def create_order(payload: schemas.OrderCreate, db: Session = Depends(get_db)):
    if not db.get(models.Customer, payload.customer_id):
        raise HTTPException(404, "Customer not found")
    total = Decimal("0.00")
    order_items = []
    for item in payload.items:
        product = db.get(models.Product, item.product_id)
        if not product: raise HTTPException(404, f"Product {item.product_id} not found")
        if product.quantity < item.quantity:
            raise HTTPException(400, f"Insufficient stock for {product.name}")
        product.quantity -= item.quantity
        total += Decimal(product.price) * item.quantity
        order_items.append(models.OrderItem(product_id=product.id, quantity=item.quantity, unit_price=product.price))
    order = models.Order(customer_id=payload.customer_id, total_amount=total, items=order_items)
    db.add(order); db.commit(); db.refresh(order)
    return db.query(models.Order).options(joinedload(models.Order.items)).get(order.id)

@app.get("/orders", response_model=list[schemas.OrderOut])
def get_orders(db: Session = Depends(get_db)):
    return db.query(models.Order).options(joinedload(models.Order.items)).order_by(models.Order.id.desc()).all()

@app.get("/orders/{order_id}", response_model=schemas.OrderOut)
def get_order(order_id: int, db: Session = Depends(get_db)):
    order = db.query(models.Order).options(joinedload(models.Order.items)).filter(models.Order.id == order_id).first()
    if not order: raise HTTPException(404, "Order not found")
    return order

@app.delete("/orders/{order_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_order(order_id: int, db: Session = Depends(get_db)):
    order = db.get(models.Order, order_id)
    if not order: raise HTTPException(404, "Order not found")
    db.delete(order); db.commit()

@app.get("/dashboard")
def dashboard(db: Session = Depends(get_db)):
    return {
        "total_products": db.query(models.Product).count(),
        "total_customers": db.query(models.Customer).count(),
        "total_orders": db.query(models.Order).count(),
        "low_stock_products": db.query(models.Product).filter(models.Product.quantity <= 5).count(),
    }
