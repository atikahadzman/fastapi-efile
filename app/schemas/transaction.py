from pydantic import BaseModel, ConfigDict, field_validator
from datetime import date, datetime
from typing import Optional
from app.schemas.dateformat import DateFormat

class TransactionCreate(BaseModel):
    transID: int
    staffId: int
    categoryId: int
    cabinetid: int
    levelid: int
    fileId: int
    fileDateTaken: date
    fileDateReturn: date
    fileTransStatus: date
    subid: int


class TransactionUpdate(BaseModel):
    staffId: int | None = None
    categoryId: int | None = None
    cabinetid: int | None = None
    levelid: int | None = None
    fileId: int | None = None
    fileDateIn: date | None = None
    fileDateTaken: date | None = None
    fileDateReturn: date | None = None
    fileTransStatus: str | None = None
    subid: int | None = None
    

class TransactionResponse(BaseModel):
    transID: int | None = None
    staffId: int | None = None
    staffName: str | None = None
    categoryId: int | None = None
    cabinetid: int | None = None
    levelid: int | None = None
    fileId: int | None = None
    fileNo: str | None = None
    fileName: str | None = None
    fileDateTaken: Optional[str] = None
    fileDateReturn: Optional[str] = None
    fileTransStatus: str | None = None
    subid: int | None = None

    @field_validator("fileDateTaken", "fileDateReturn", mode="before")
    @classmethod
    def format_dates(cls, value):
        if isinstance(value, (date, datetime)):
            return DateFormat(value)
        return value

    model_config = ConfigDict(from_attributes=True)