import requests

def get_snap_data():
  response = requests.get("https://remotive.com/api/remote-jobs")
  data = response.json();
  jobs = data["jobs"];
  job_thumbnail = [];
  for job in jobs:
    title = job.get("title")
    company_name = job.get("company_name")
    company_logo = job.get("company_logo")
    category = job.get("category")
    tags = job.get("tags")
    job_type = job.get("job_type")
    publication_date = job.get("publication_date")
    candidate_required_location = job.get("candidate_required_location")
    salary = job.get("salary")
    job_thumbnail.append({
    "title":title,
    "company":company_name,
    "company_logo":company_logo,
    "category":category,
    "tags":tags,
    "job_type":job_type,
    "publication_date":publication_date,
    "candidate_required_location":candidate_required_location,
    "salary":salary
  })
  return job_thumbnail
  