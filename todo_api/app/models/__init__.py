from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

class TaskCreate(BaseModel):
    """Модель для создания задачи"""
    title: str = Field(..., min_length=1, max_length=100, description="Название задачи")
    description: Optional[str] = Field(None, max_length=500, description="Описание задачи")
    completed: bool = Field(False, description="Статус выполнения")
    priority: int = Field(1, ge=1, le=5, description="Приоритет (1-5)")

class Task(TaskCreate):
    """Модель задачи с ID и датой создания"""
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class TaskUpdate(BaseModel):
    """Модель для обновления задачи"""
    title: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    completed: Optional[bool] = None
    priority: Optional[int] = Field(None, ge=1, le=5)