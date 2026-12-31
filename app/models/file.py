from sqlalchemy import Column, Integer, String
from app.db.database import Base
from sqlalchemy import Column, Date
from datetime import date

def today_kl():
    return datetime.now(ZoneInfo("Asia/Kuala_Lumpur")).date()

class File(Base):
    __tablename__ = "file"

    fileId = Column(Integer, primary_key=True, nullable=False)
    fileNo = Column(String(30), unique=True, nullable=False)
    fileName = Column(String(100), unique=False, nullable=False)
    fileDateIn = Column(
        Date,
        default=today_kl,
        nullable=False
    )
    categoryId = Column(Integer, unique=False, nullable=False)
    cabinetid = Column(Integer, unique=False, index=True)
    levelid = Column(Integer, unique=False, index=True)
    subid = Column(Integer, unique=False, index=True)
    fileStatus = Column(String(30), unique=False, nullable=False)
    fileStat = Column(String(30), unique=False, nullable=False)
