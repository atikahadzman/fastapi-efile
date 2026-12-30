from pydantic import BaseModel, ConfigDict, field_validator
from datetime import date, datetime
from typing import Optional
from app.schemas.dateformat import DateFormat
from app.schemas.pagination import PaginatedResponse

class TransactionCreate(BaseModel):
    staffId: int
    categoryId: int
    cabinetid: int
    levelid: int
    fileId: int
    fileDateTaken: date
    fileDateReturn: date | None = None
    fileTransStatus: str
    subid: int

    @field_validator("fileDateTaken", "fileDateReturn", mode="before")
    @classmethod
    def parse_dates(cls, value):
        if value == "":
            return None

        if isinstance(value, str):
            for fmt in ("%d %B %Y", "%d %b %Y"):  # 21 September 2016 / 21 Sep 2016
                try:
                    return datetime.strptime(value, fmt).date()
                except ValueError:
                    pass

        return value  # Pydantic handles ISO dates like 2016-05-21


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
    categoryCode: str | None = None
    categoryName: str | None = None
    cabinetid: int | None = None
    cabinetNo: str | None = None
    levelid: int | None = None
    levelNo: str | None = None
    fileId: int | None = None
    fileNo: str | None = None
    fileName: str | None = None
    fileDateTaken: Optional[str] = None
    fileDateReturn: Optional[str] = None
    fileTransStatus: str | None = None
    subid: int | None = None
    subName: str | None = None

    @field_validator("fileDateTaken", "fileDateReturn", mode="before")
    @classmethod
    def format_dates(cls, value):
        if isinstance(value, (date, datetime)):
            return DateFormat(value)
        return value

    model_config = ConfigDict(from_attributes=True)

TransactionPaginationResponse = PaginatedResponse[TransactionResponse]