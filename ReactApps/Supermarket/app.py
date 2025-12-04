from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, ForeignKey, func
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from pydantic import BaseModel
from datetime import datetime
import uvicorn
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=['http://locolhost:3000'],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers = ["*"],
)

# Database connection (replace with your credentials)
database_string = ('mssql+pyodbc://KARANJA-PC\\SQLEXPRESS/Supermarket'
                   '?driver=ODBC+Driver+17+for+SQL+Server'
                   '&trusted_connection=yes')
engine = create_engine(database_string)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Database Models
class Product(Base):
    __tablename__ = 'products'
    product_id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    description = Column(String)
    price = Column(Float, nullable=False)
    category = Column(String)

class Inventory(Base):
    __tablename__ = 'inventory'
    inventory_id = Column(Integer, primary_key=True, autoincrement=True)
    product_id = Column(Integer, ForeignKey('products.product_id'), nullable=False)
    quantity = Column(Integer, nullable=False)
    last_updated = Column(DateTime, default=datetime.utcnow)

class Sale(Base):
    __tablename__ = 'sales'
    sale_id = Column(Integer, primary_key=True, autoincrement=True)
    sale_date = Column(DateTime, default=datetime.utcnow)
    total_amount = Column(Float, nullable=False)
    payment_method = Column(String)

class SaleDetail(Base):
    __tablename__ = 'sale_details'
    detail_id = Column(Integer, primary_key=True, autoincrement=True)
    sale_id = Column(Integer, ForeignKey('sales.sale_id'), nullable=False)
    product_id = Column(Integer, ForeignKey('products.product_id'), nullable=False)
    quantity = Column(Integer, nullable=False)
    price_at_sale = Column(Float, nullable=False)

Base.metadata.create_all(bind=engine)

# Pydantic Models
class ProductCreate(BaseModel):
    name: str
    description: str
    price: float
    category: str

class SaleDetailCreate(BaseModel):
    product_id: int
    quantity: int
    price_at_sale: float

class SaleCreate(BaseModel):
    payment_method: str
    details: list[SaleDetailCreate]

# API Endpoints
@app.post("/products")
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    db_product = Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    db.add(Inventory(product_id=db_product.product_id, quantity=0))
    db.commit()
    return db_product

@app.get("/products")
def list_products(db: Session = Depends(get_db)):
    return db.query(Product).all()

@app.get("/inventory")
def list_inventory(db: Session = Depends(get_db)):
    return db.query(Inventory).all()

@app.put("/inventory/{product_id}")
def update_inventory(product_id: int, quantity: int, db: Session = Depends(get_db)):
    inventory = db.query(Inventory).filter(Inventory.product_id == product_id).first()
    if not inventory:
        raise HTTPException(status_code=404, detail="Inventory not found")
    inventory.quantity = quantity
    inventory.last_updated = datetime.utcnow()
    db.commit()
    return inventory

@app.post("/sales")
def create_sale(sale: SaleCreate, db: Session = Depends(get_db)):
    total_amount = sum(detail.quantity * detail.price_at_sale for detail in sale.details)
    db_sale = Sale(total_amount=total_amount, payment_method=sale.payment_method)
    db.add(db_sale)
    db.commit()
    db.refresh(db_sale)
    for detail in sale.details:
        db_detail = SaleDetail(
            sale_id=db_sale.sale_id,
            product_id=detail.product_id,
            quantity=detail.quantity,
            price_at_sale=detail.price_at_sale
        )
        db.add(db_detail)
        inventory = db.query(Inventory).filter(Inventory.product_id == detail.product_id).first()
        if inventory and inventory.quantity >= detail.quantity:
            inventory.quantity -= detail.quantity
            inventory.last_updated = datetime.utcnow()
        else:
            raise HTTPException(status_code=400, detail="Insufficient inventory")
    db.commit()
    return db_sale

@app.get("/reports/sales_per_product")
def sales_per_product(db: Session = Depends(get_db)):
    result = db.query(
        Product.product_id,
        Product.name,
        func.sum(SaleDetail.quantity).label('total_quantity'),
        func.sum(SaleDetail.quantity * SaleDetail.price_at_sale).label('total_sales')
    ).join(SaleDetail, Product.product_id == SaleDetail.product_id
    ).group_by(Product.product_id, Product.name
    ).all()
    return [{"product_id": r.product_id, "name": r.name, "total_quantity": r.total_quantity, "total_sales": r.total_sales} for r in result]

@app.get("/reports/total_sales")
def total_sales(db: Session = Depends(get_db)):
    total = db.query(func.sum(Sale.total_amount)).scalar()
    return {"total_sales": total or 0}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)