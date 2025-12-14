from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database.db import SessionLocal, engine
from database import models, crud
from schemas import TaskCreate, TaskUpdate

# Создание таблиц в бд
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="ToDo API")

# Функция get_db создает подключение к БД и передает его эндпоинтам
# FastAPI автоматически закрывает соединение после запроса
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Создание задачи
@app.post("/tasks")
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    return crud.create_task(db, task)

# Получение всех задач (с фильтром по статусу)
@app.get("/tasks")
def read_tasks(is_completed: bool = None, db: Session = Depends(get_db)):
    return crud.get_tasks(db, is_completed)

# Обновление задачи
@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: TaskUpdate, db: Session = Depends(get_db)):
    updated_task = crud.update_task(db, task_id, task)
    if not updated_task:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    return updated_task

# Удаление задачи
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    deleted_task = crud.delete_task(db, task_id)
    if not deleted_task:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    return {"message": "Задача удалена"}
