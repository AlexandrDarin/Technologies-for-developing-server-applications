from fastapi import FastAPI, HTTPException, Query, Path, status
from typing import List, Optional
from app.models import TaskCreate, Task, TaskUpdate
from app.routes import db
from app.core.config import settings
from app.core.logger import logger

app = FastAPI(
    title=settings.app_name,
    description="API для управления задачами (Практическая работа №2)",
    version=settings.version,
    debug=settings.debug
)

@app.get("/", tags=["Root"])
async def root():
    """Корневой эндпоинт"""
    logger.info("Root endpoint accessed")
    return {
        "message": f"Добро пожаловать в {settings.app_name}!",
        "docs": "/docs",
        "redoc": "/redoc",
        "environment": settings.environment
    }

@app.get("/tasks", response_model=List[Task], tags=["Tasks"])
async def get_tasks(
    skip: int = Query(0, ge=0, description="Сколько задач пропустить"),
    limit: int = Query(10, ge=1, le=100, description="Сколько задач вернуть"),
    completed: Optional[bool] = Query(None, description="Фильтр по статусу")
):
    """Получить список всех задач"""
    logger.info(f"Getting tasks with skip={skip}, limit={limit}, completed={completed}")
    return db.get_all(skip=skip, limit=limit, completed=completed)

@app.get("/tasks/{task_id}", response_model=Task, tags=["Tasks"])
async def get_task(
    task_id: int = Path(..., ge=1, description="ID задачи")
):
    """Получить задачу по ID"""
    logger.info(f"Getting task with id={task_id}")
    task = db.get_by_id(task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Задача с ID {task_id} не найдена"
        )
    return task

@app.post("/tasks", response_model=Task, status_code=status.HTTP_201_CREATED, tags=["Tasks"])
async def create_task(task: TaskCreate):
    """Создать новую задачу"""
    logger.info(f"Creating new task: {task.title}")
    return db.create(task)

@app.put("/tasks/{task_id}", response_model=Task, tags=["Tasks"])
async def update_task(
    task_id: int = Path(..., ge=1, description="ID задачи"),
    task_update: TaskUpdate = None
):
    """Обновить существующую задачу"""
    logger.info(f"Updating task with id={task_id}")
    
    if task_update is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Нет данных для обновления"
        )
    
    updated_task = db.update(task_id, task_update)
    if not updated_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Задача с ID {task_id} не найдена"
        )
    return updated_task

@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Tasks"])
async def delete_task(
    task_id: int = Path(..., ge=1, description="ID задачи")
):
    """Удалить задачу по ID"""
    logger.info(f"Deleting task with id={task_id}")
    deleted = db.delete(task_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Задача с ID {task_id} не найдена"
        )
    return None

@app.get("/tasks/stats", tags=["Tasks"])
async def get_statistics():
    """Получить статистику по задачам"""
    logger.info("Getting task statistics")
    return db.get_stats()

@app.get("/tasks/search/{query}", tags=["Search"])
async def search_tasks(
    query: str = Path(..., min_length=1, description="Поисковый запрос"),
    case_sensitive: bool = Query(False, description="Учитывать регистр?"),
    limit: int = Query(10, ge=1, le=50, description="Лимит результатов")
):
    """Поиск задач по названию"""
    logger.info(f"Searching tasks with query='{query}'")
    tasks = db.get_all()
    results = []
    
    for task in tasks:
        task_title = task.title if case_sensitive else task.title.lower()
        search_query = query if case_sensitive else query.lower()
        
        if search_query in task_title:
            results.append(task)
    
    return results[:limit]

@app.get("/health", tags=["Health"])
async def health_check():
    """Проверка работоспособности"""
    return {
        "status": "healthy",
        "tasks_count": len(db.get_all()),
        "environment": settings.environment
    }