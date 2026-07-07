from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI
from app.routers.job import router as job_router
from fastapi.middleware.cors import CORSMiddleware
from app.database.database import Base
from app.models.job import Job
from app.database.database import engine 
from app.core.logger import logger

app = FastAPI()

app.include_router(job_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins="http://localhost:3000",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

try:
  Base.metadata.create_all(bind = engine)
  logger.info("Database Connected!")
except Exception as e:
  logger.error("Database Conncetion Failed")

@app.get("/")
def home():
  return{
    "message":"Welcome to Job Portal"
  }