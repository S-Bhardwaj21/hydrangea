from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class WorkOrderBase(BaseModel):
    inspiration_image_url: str
    description: Optional[str] = None

class WorkOrderCreate(WorkOrderBase):
    pass

class WorkOrder(WorkOrderBase):
    id: int
    user_id: str
    status: str = "draft"  # Initial state
    created_at: datetime

    class Config:
        from_attributes = True