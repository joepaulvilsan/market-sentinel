from fastapi import FastAPI,Depends
from sqlalchemy import create_engine, text
import os
from sqlalchemy.orm import Session
from database import get_db

app = FastAPI()

# The "Senior" way: Get the password from the environment 
# In Docker, 'db' is the name of the computer we are talking to
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)

@app.get("/")
def read_root():
    return {"message": "Gateway is online"}

@app.get("/db-test")
def test_db(db: Session = Depends(get_db)):
    try:
        # We use the 'db' session provided by our helper
        result = db.execute(text("SELECT version();"))
        version = result.fetchone()
        return {"status": "Connected to DB!", "pg_version": version[0]}
    except Exception as e:
        return {"status": "Connection Failed", "error": str(e)}