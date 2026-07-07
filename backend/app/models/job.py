from app.database.database import Base
from sqlalchemy import Column,Integer,String,ARRAY,Date

class Job(Base):
  __tablename__="jobs"
  id = Column(Integer,primary_key = True,index = True)
  title = Column(String)
  company = Column(String)
  company_logo = Column(String)
  category = Column(String)
  tags = Column(ARRAY(String))
  publication_date = Column(Date)
  required_location = Column(String)
  salary = Column(String)