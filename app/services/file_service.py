import math
from fastapi import HTTPException, status
from datetime import datetime
from zoneinfo import ZoneInfo
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.models.cabinet import Cabinet
from app.models.category import Category
from app.models.file import File
from app.models.level import Level
from app.models.sub_category import SubCategory
from app.schemas.file import FileCreate, FileUpdate

def fetch_all_file(
        db: Session,
        page: int = 1,
        page_size: int = 10
    ):
        page = max(page, 1)
        page_size = max(page_size, 1)
        offset = (page - 1) * page_size
        total_records = db.query(File).count()

        files = (
            db.query(
                File,
                Category.categoryCode.label("categoryCode"),
                SubCategory.subName.label("subName"),
                Cabinet.cabinetNo.label("cabinetNo"),
                Level.levelNo.label("levelNo"),
                Level.levelDesc.label("levelDesc")
            )
            .outerjoin(
                Category,
                File.categoryId == Category.categoryId
            )
            .outerjoin(
                SubCategory,
                File.subid == SubCategory.subid
            )
            .outerjoin(
                Cabinet,
                File.cabinetid == Cabinet.cabinetid
            )
            .outerjoin(
                Level,
                File.levelid == Level.levelid
            )
            .order_by(File.fileDateIn)
            .offset(offset)
            .limit(page_size)
            .all()
        )

        result = [
            {
                "fileId": f.fileId,
                "fileNo": f.fileNo,
                "fileName": f.fileName,
                "fileDateIn": f.fileDateIn,
                "categoryId": f.categoryId,
                "categoryCode": categoryCode,
                "cabinetid": f.cabinetid,
                "cabinetNo": cabinetNo,
                "levelid": f.levelid,
                "levelNo": levelNo,
                "levelDesc": levelDesc,
                "subid": f.subid,
                "subName": subName,
                "fileStatus": f.fileStatus,
                "fileStat": f.fileStat
            }
            for f, categoryCode, subName, cabinetNo, levelNo, levelDesc in files
        ]

        total_pages = math.ceil(total_records / page_size)
        
        return {
            "data": result,
            "pagination": {
                "current_page": page,
                "page_size": page_size,
                "total_records": total_records,
                "total_pages": total_pages,
                "has_next": page < total_pages,
                "has_previous": page > 1
            }
        }


def fetch_file_by_id(db: Session, fileId: int):
    row = (
        db.query(
            File,
            Category.categoryCode.label("categoryCode"),
            SubCategory.subName.label("subName"),
            Cabinet.cabinetNo.label("cabinetNo"),
            Level.levelNo.label("levelNo"),
            Level.levelDesc.label("levelDesc")
        )
        .outerjoin(
            Category,
            File.categoryId == Category.categoryId
        )
        .outerjoin(
            SubCategory,
            File.subid == SubCategory.subid
        )
        .outerjoin(
            Cabinet,
            File.cabinetid == Cabinet.cabinetid
        )
        .outerjoin(
            Level,
            File.levelid == Level.levelid
        )
        .filter(File.fileId == fileId)
        .first()
    )

    if row is None:
        return None

    f = row.File

    return {
        "fileId": f.fileId,
        "fileNo": f.fileNo,
        "fileName": f.fileName,
        "fileDateIn": f.fileDateIn,
        "categoryId": f.categoryId,
        "categoryCode": row.categoryCode,
        "cabinetid": f.cabinetid,
        "cabinetNo": row.cabinetNo,
        "levelid": f.levelid,
        "levelNo": row.levelNo,
        "levelDesc": row.levelDesc,
        "subid": f.subid,
        "subName": row.subName,
        "fileStatus": f.fileStatus,
        "fileStat": f.fileStat,
    }


def create_file(
        db: Session, 
        file_data: FileCreate
    ):
    data = file_data.model_dump()

    new_file = File(
        fileNo = data["fileNo"],
        fileName = data["fileName"],
        fileDateIn = Column(
            DateTime(timezone=True),
            default=lambda: datetime.now(ZoneInfo("Asia/Kuala_Lumpur"))
        ),
        categoryId = data["categoryId"],
        cabinetid = data["cabinetid"],
        levelid = data["levelid"],
        subid = data["subid"],
        fileStatus = data["fileStatus"],
        fileStat = data["fileStat"],
    )

    db.add(new_file)
    db.commit()
    db.refresh(new_file)
    return new_file


def update_file(
    db: Session,
    fileId: int,
    data: FileUpdate
):
    file = db.query(File).filter(File.fileId == fileId).first()

    if file is None:
        return None

    update_data = data.model_dump(exclude_unset=True, exclude={"fileId"})
    if "categoryId" in update_data:
        category = db.query(Category).filter(
            Category.categoryId == update_data["categoryId"]
        ).first()

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"The category does not exist"
        )


    for field, value in update_data.items():
        setattr(file, field, value)

    db.commit()
    # db.refresh(file)

    return fetch_file_by_id(db, fileId)


def delete_file(db: Session, fileId: int):
    file = fetch_file_by_id(db, fileId)

    if file is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"This file does not exist"
        )

    db.delete(file)
    db.commit()

    return file

def update_category_info(
    db: Session,
):
    file = fetch_all_file()

    if file is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"This file does not exist"
        )

    category = db.query(Category).filter(
        Category.categoryId == data.categoryId
    ).first()

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"The category does not exist"
        )

    update_data = data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(file, field, value)

    db.commit()
    db.refresh(file)

    return file
