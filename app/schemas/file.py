from typing import List, Optional, Union
from pydantic import BaseModel, ConfigDict
from datetime import date, datetime

class FileCreate(BaseModel):
    fileNo: str
    fileName: str
    fileDateIn: date
    categoryId: int
    cabinetid: int
    levelid: int
    subid: int
    fileStatus: str
    fileStat: str


class FileUpdate(BaseModel):
    # fileId: int | None = None
    fileNo: str | None = None
    fileName: str | None = None
    fileDateIn: date | None = None
    categoryId: int | None = None
    cabinetid: int | None = None
    levelid: int | None = None
    subid: int | None = None
    fileStatus: str | None = None
    fileStat: str | None = None
    

class FileResponse(BaseModel):
    fileId: int
    fileNo: Optional[str] = None
    fileName: Optional[str] = None
    fileDateIn: Optional[Union[datetime, date]] = None
    categoryId: Optional[int] = None
    categoryCode: Optional[str] = None
    cabinetid: Optional[int] = None
    cabinetNo: Optional[Union[int, str]] = None
    levelid: Optional[int] = None
    levelNo: Optional[Union[int, str]] = None
    levelDesc: Optional[str] = None
    subid: Optional[int] = None
    subName: Optional[str] = None
    fileStatus: Optional[Union[int, str]] = None
    fileStat: Optional[Union[int, str]] = None

    model_config = ConfigDict(from_attributes=True)

class PaginationResponse(BaseModel):
    current_page: int
    page_size: int
    total_records: int
    total_pages: int
    has_next: bool
    has_previous: bool

class FilePaginationResponse(BaseModel):
    data: List[FileResponse]
    pagination: PaginationResponse