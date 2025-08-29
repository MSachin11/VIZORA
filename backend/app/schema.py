from pydantic import BaseModel
from datetime import datetime

class DatasetCreate(BaseModel):
    name: str
    filename: str
    uploaded_at: datetime
    user_id: int

class DatasetOut(BaseModel):
    id: int
    name: str
    filename: str
    uploaded_at: datetime
    user_id: int

    class Config:
        from_attributes = True  # Pydantic v2
