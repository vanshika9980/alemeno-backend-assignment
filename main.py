from fastapi import FastAPI
from database import engine
from models import Base
from routes.jobs import router

app = FastAPI()

# Routes add karo
app.include_router(router)

# Tables create karo
Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "Database Connected Successfully"}

@app.get("/jobs")
def get_jobs():
    return {"message": "Jobs API Working"}