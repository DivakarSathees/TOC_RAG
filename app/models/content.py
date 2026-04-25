# app/models/content.py
from sqlalchemy import Column, Integer, Text, String
from app.db import Base
from pgvector.sqlalchemy import Vector

class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True)
    book_id = Column(String)
    chapter = Column(String)
    section = Column(String)
    topic = Column(String)
    page = Column(Integer)
    content = Column(Text)
    embedding = Column(Vector(768))