from sqlalchemy.orm import Session
from .models import Dataset
from .schema import DatasetCreate

def create_dataset(db: Session, dataset: DatasetCreate):
    db_dataset = Dataset(
        name=dataset.name,
        filename=dataset.filename,
        uploaded_at=dataset.uploaded_at,
        user_id=dataset.user_id
    )
    db.add(db_dataset)
    db.commit()
    db.refresh(db_dataset)
    return db_dataset

def get_datasets(db: Session):
    return db.query(Dataset).all()
