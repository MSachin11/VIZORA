from fastapi import FastAPI, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
import os
import pandas as pd
import uuid
from datetime import datetime

from .database import SessionLocal, engine, Base
from .models import Dataset
from .crud import create_dataset, get_datasets
from .schema import DatasetCreate, DatasetOut
import logging
logging.basicConfig(level=logging.DEBUG)

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Vizora Backend")

# -----------------------------
# Dependency to get DB session
# -----------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# -----------------------------
# Dummy current user (replace with real auth later)
# -----------------------------
def get_current_user():
    # For now, returning a dummy user
    return {"id": 1, "username": "test_user"}

# -----------------------------
# Upload CSV file
# -----------------------------
@app.post("/upload/", response_model=DatasetOut)
async def upload_file(file: UploadFile = File(...), db: Session = Depends(get_db)):
    # Only allow CSV
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files allowed")

    upload_folder = "uploads/"
    os.makedirs(upload_folder, exist_ok=True)
    
    # Unique filename
    unique_filename = f"{uuid.uuid4()}_{file.filename}"
    file_path = os.path.join(upload_folder, unique_filename)
    
    # Save file
    with open(file_path, "wb") as f:
        f.write(await file.read())

    # Validate CSV
    try:
        df = pd.read_csv(file_path)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Invalid CSV file: {str(e)}")

    # Create DB record
    current_user = get_current_user()
    dataset_data = DatasetCreate(
        name=file.filename,
        filename=file_path,
        uploaded_at=datetime.utcnow(),
        user_id=current_user["id"]
    )
    dataset_record = create_dataset(db, dataset_data)

    return dataset_record

# -----------------------------
# List all datasets
# -----------------------------
@app.get("/datasets/", response_model=list[DatasetOut])
def list_datasets(db: Session = Depends(get_db)):
    return get_datasets(db)
