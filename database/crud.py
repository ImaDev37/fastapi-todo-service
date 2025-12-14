from sqlalchemy.orm import Session
from .models import Task
from schemas import TaskCreate, TaskUpdate


# Создание новой задачи
def create_task(db: Session, task: TaskCreate):
    new_task = Task(
        title=task.title,
        description=task.description,
        is_completed=False
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

# Получение задач (с фильтром по статусу и сортировкой по дате)
def get_tasks(db: Session, is_completed=None):
    query = db.query(Task)
    if is_completed is not None:
        query = query.filter(Task.is_completed == is_completed)
    query = query.order_by(Task.created_at)
    return query.all()

# Обновление задачи
def update_task(db: Session, task_id: int, task: TaskUpdate):
    db_task = db.query(Task).filter(Task.id == task_id).first()
    if not db_task:
        return None
    db_task.title = task.title
    db_task.description = task.description
    if task.is_completed is not None:
        db_task.is_completed = task.is_completed
    db.commit()
    db.refresh(db_task)
    return db_task

# Удаление задачи
def delete_task(db: Session, task_id: int):
    db_task = db.query(Task).filter(Task.id == task_id).first()
    if not db_task:
        return None
    db.delete(db_task)
    db.commit()
    return db_task
