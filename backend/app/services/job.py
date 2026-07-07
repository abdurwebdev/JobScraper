from app.models.job import Job
from datetime import datetime
from fastapi import HTTPException

def save_scrape_data_todb(data,db):
  print(data)
  for job in data:
    newjob = Job(
      title = job["title"],
      company = job["company"],
      company_logo = job["company_logo"],
      category = job["category"],
      tags = job["tags"],
      publication_date = datetime.fromisoformat(job["publication_date"]).date(),
      required_location = job["candidate_required_location"],
      salary = job["salary"]
    )
    db.add(newjob)
  db.commit()
  
  return {
    "message":"Jobs saved successfully"
  }

def get_jobs_thumbnails(db):
  alljobs = db.query(Job).all()
  if not alljobs:
    raise HTTPException(
      status_code = 404,
      detail = "Job Not Found!"
    )
  return alljobs