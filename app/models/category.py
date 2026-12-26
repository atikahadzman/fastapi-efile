from sqlalchemy import Column, Integer, String
from app.db.database import Base


class Category(Base):
    __tablename__ = "category"

    categoryId = Column(Integer, primary_key=True, index=True)
    categoryCode = Column(String(30), unique=True, index=True)
    categoryName = Column(String(50), unique=True, nullable=False)
