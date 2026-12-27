import logging
import json
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.db.database import get_db
from app.schemas.file import FileCreate, FileUpdate, FileResponse, FilePaginationResponse
from app.services import file_service
from app.dependencies import get_db, require_role

router = APIRouter(
    prefix="/file", 
    tags=["file"],
    dependencies=[
        Depends(require_role("admin", "staff"))
    ]
)

# get all file
@router.get("", response_model=FilePaginationResponse)
def get_all_file(
        db: Session = Depends(get_db), 
        page: int = 1,
        page_size: int = 10
    ):
    return file_service.fetch_all_file(db, page=page, page_size=page_size)


# get file by fileId
@router.get("/{fileId:path}")
def get_file_by_id(
    fileId: int,
    db: Session = Depends(get_db)
):
    # print("Received fileId:", repr(fileId))
    file_record = file_service.fetch_file_by_id(db, fileId)

    if file_record is None:
        raise HTTPException(
            status_code=404,
            detail="File record not found"
        )

    return file_record


# save file records
@router.post("/", response_model=FileResponse)
def create_file(
    file: FileCreate, 
    db: Session = Depends(get_db)
):
    return file_service.create_file(db, file)


# update file
@router.put("/{fileId}", response_model=FileResponse)
def update_file(
    fileId: int,
    file_data: FileUpdate,
    db: Session = Depends(get_db)
):
    try:
        file = file_service.update_file(
            db, fileId, file_data
        )

        if file is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="File record not found"
            )

        return file

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="File update failed due to a duplicate or invalid database value"
        )


# delete file 
@router.delete("/{fileId}")
def delete_file(
    fileId: int,
    db: Session = Depends(get_db)
):
    file = file_service.delete_file(db, fileId)

    if file is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="File record not found"
        )

    return {
        "message": "File deleted successfully",
        "file number": fileId
    }
