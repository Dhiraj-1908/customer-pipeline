from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import time

from models.customer import Base, Customer
from database import engine, get_db
from services.ingestion import fetch_all_customers, upsert_customers

def wait_for_db(retries: int = 10, delay: int = 3):
    for attempt in range(retries):
        try:
            with engine.connect():
                print("✅ Database is ready!")
                return
        except Exception as e:
            print(f"⏳ Waiting for database... attempt {attempt + 1}/{retries} — {e}")
            time.sleep(delay)
    raise RuntimeError("❌ Could not connect to database.")

wait_for_db()
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Customer Pipeline Service")

@app.get("/api/health")
def health():
    return {"status": "healthy", "service": "pipeline-service"}

@app.post("/api/ingest")
def ingest(db: Session = Depends(get_db)):
    try:
        customers = fetch_all_customers()
        count = upsert_customers(db, customers)
        return {"status": "success", "records_processed": count}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/customers")
def list_customers(page: int = 1, limit: int = 10, db: Session = Depends(get_db)):
    total = db.query(Customer).count()
    rows  = db.query(Customer).offset((page - 1) * limit).limit(limit).all()
    data  = [row.__dict__ for row in rows]
    for d in data:
        d.pop("_sa_instance_state", None)
    return {"data": data, "total": total, "page": page, "limit": limit}

@app.get("/api/customers/{customer_id}")
def get_customer(customer_id: str, db: Session = Depends(get_db)):
    row = db.query(Customer).filter(Customer.customer_id == customer_id).first()
    if not row:
        raise HTTPException(status_code=404, detail="Customer not found")
    data = row.__dict__.copy()
    data.pop("_sa_instance_state", None)
    return data