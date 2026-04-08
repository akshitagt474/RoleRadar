from sqlalchemy import Column, Integer, String, Text, DateTime
from ..database import Base
import datetime

class JobTable(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    company = Column(String)
    location = Column(String, nullable=True)
    summary = Column(Text)
    created_at = Column(DateTime, default=lambda: datetime.datetime.now(datetime.timezone.utc))