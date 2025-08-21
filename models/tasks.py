from sqlalchemy import Boolean, CheckConstraint, Column, ForeignKey, Integer, String
from db_config import Base

class Task(Base):
    __tablename__ = 'tasks'

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True, unique=True)
    description = Column(String, index=True)
    priority = Column(Integer, index=True,)

    __table_args__ = (
        CheckConstraint('priority >= 0 AND priority <= 5', name='check_priority_range'),
    )