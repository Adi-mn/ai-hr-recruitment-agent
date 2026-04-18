from datetime import datetime

from sqlalchemy import Column, DateTime, Integer, String, Text

from database.base import Base


class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(120), nullable=False)
    department = Column(String(80), nullable=False)
    description = Column(Text, nullable=False)
    required_skills = Column(Text, nullable=False)
    min_experience_years = Column(Integer, default=0, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self) -> str:
        return f"<Job id={self.id} title={self.title}>"
