from datetime import datetime

from sqlalchemy import Column, DateTime, Integer, String, Text

from database.base import Base


class Candidate(Base):
    __tablename__ = "candidates"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(80), nullable=False)
    last_name = Column(String(80), nullable=False)
    email = Column(String(256), unique=True, nullable=False, index=True)
    skills = Column(Text, nullable=False)
    experience_years = Column(Integer, default=0, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self) -> str:
        return f"<Candidate id={self.id} email={self.email}>"
