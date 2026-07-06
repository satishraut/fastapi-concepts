from pydantic import BaseModel
from fastapi import FastAPI, Depends, HTTPException

from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.orm import declarative_base, sessionmaker, Session

#import sqlite3

app = FastAPI()

DATABASE_URL = "sqlite:///./sqlite1.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Todo(Base):
    __tablename__ = "todos"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    completed = Column(Boolean, default=False)

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home(db: Session = Depends(get_db)):
    return {"message": "DB connection successful!"}
# USING SQLALCHEMY

@app.post("/todos/")
def create_todo(name: str, db: Session = Depends(get_db)):
    todo = Todo(name=name, completed=False)
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return {
        "message": "Todo created successfully!",
        "todo": todo}

@app.get("/todos/")
def read_todos(db: Session = Depends(get_db)):
    todos = db.query(Todo).all()
    return {"todos": todos}

@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, name: str = None, completed: bool = None, db: Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    if name is not None:
        todo.name = name
    if completed is not None:
        todo.completed = completed
    db.commit()
    db.refresh(todo)
    return {"message": "Todo updated successfully!", "todo": todo}

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    db.delete(todo)
    db.commit()
    return {"message": "Todo deleted successfully!"}

@app.get("/todos/{todo_id}")
def read_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return {"todo": todo}
""" 
RAW SQLITE3 DATABASE CONNECTION
conn = sqlite3.connect('sqlite.db', check_same_thread=False)
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS todos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        completed BOOLEAN NOT NULL DEFAULT FALSE
    )
''')
conn.commit()

@app.get("/")
def home():
    return {"message": "Welcome to the Todo API!"} """