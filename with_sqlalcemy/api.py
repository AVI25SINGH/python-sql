from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from models import User
from database import SessionLocal

app = FastAPI()

@app.post("/users/")
def create_user(name: str, email: str, db: Session = Depends(get_db)):
    user = User(name=name, email=email)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user