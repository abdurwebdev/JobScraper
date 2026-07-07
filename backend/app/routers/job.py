from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.scrappers.jobscrapper import get_snap_data
from app.services.job import save_scrape_data_todb,get_jobs_thumbnails
from app.database.database import get_db

router = APIRouter(
  prefix = "/api/job",
  tags = ["Job Routes"]
)

@router.get("/all")
def get_data(db:Session = Depends(get_db)):
  return get_jobs_thumbnails(db)
