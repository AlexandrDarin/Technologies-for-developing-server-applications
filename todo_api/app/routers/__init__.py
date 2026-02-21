from datetime import datetime
from typing import Dict, List, Optional
from app.models import Task, TaskCreate, TaskUpdate

class TaskDatabase:
    def __init__(self):
        self.tasks: Dict[int, Task] = {}
        self.counter = 0
    
    def create(self, task_data: TaskCreate) -> Task:
        """Создать новую задачу"""
        self.counter += 1
        task = Task(
            id=self.counter,
            created_at=datetime.now(),
            **task_data.model_dump()
        )
        self.tasks[task.id] = task
        return task
    
    def get_all(self, skip: int = 0, limit: int = 10, completed: Optional[bool] = None) -> List[Task]:
        """Получить список задач"""
        tasks = list(self.tasks.values())
        
        if completed is not None:
            tasks = [t for t in tasks if t.completed == completed]
        
        tasks.sort(key=lambda x: (-x.priority, x.created_at))
        return tasks[skip:skip + limit]
    
    def get_by_id(self, task_id: int) -> Optional[Task]:
        """Получить задачу по ID"""
        return self.tasks.get(task_id)
    
    def update(self, task_id: int, task_update: TaskUpdate) -> Optional[Task]:
        """Обновить задачу"""
        if task_id not in self.tasks:
            return None
        
        current_task = self.tasks[task_id]
        update_data = task_update.model_dump(exclude_unset=True)
        updated_task = current_task.model_copy(update=update_data)
        self.tasks[task_id] = updated_task
        return updated_task
    
    def delete(self, task_id: int) -> bool:
        """Удалить задачу"""
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False
    
    def get_stats(self) -> dict:
        """Получить статистику"""
        total = len(self.tasks)
        completed = sum(1 for t in self.tasks.values() if t.completed)
        return {
            "total_tasks": total,
            "completed_tasks": completed,
            "pending_tasks": total - completed,
            "avg_priority": sum(t.priority for t in self.tasks.values()) / total if total > 0 else 0
        }

db = TaskDatabase()