from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.models.category import Category
from app.models.cabinet import Cabinet
from app.models.sub_category import SubCategory
from app.models.level import Level
from app.schemas.level import LevelCreate, LevelUpdate
from app.utils.pagination import paginate

def fetch_all_level(
    db: Session,
    page: int = 1, 
    page_size: int = 10
):

    query = (
        db.query(
            Level,
            Cabinet.cabinetNo.label("cabinetNo"),
            SubCategory.subName.label("subName"),
            Category.categoryCode.label("categoryCode"),
            Category.categoryName.label("categoryName"),
        )
        .select_from(Level)
        .outerjoin(
            Cabinet,
            Level.cabinetid == Cabinet.cabinetid
        )
        .outerjoin(
            SubCategory,
            Level.subid == SubCategory.subid
        )
        .outerjoin(
            Category,
            Level.categoryId == Category.categoryId
        )
        .order_by(Level.levelid.desc())
    )

    rows, pagination = paginate(query, page, page_size)

    data = [
        {
            "levelid": l.levelid,
            "levelNo": l.levelNo,
            "levelDesc": l.levelDesc,
            "cabinetid": l.cabinetid,
            "cabinetNo": cabinetNo,
            "subid": l.subid,
            "subName": subName,
            "categoryId": l.categoryId,
            "categoryCode": categoryCode,
            "categoryName": categoryName,
        }
        for l, cabinetNo, subName, categoryCode, categoryName in rows
    ]

    return {
        "data": data, 
        "pagination": pagination
    }


def fetch_level_by_id(db: Session, levelid: int):
    return (
        db.query(Level)
        .filter(Level.levelid == levelid)
        .first()
    )


def create_level(
        db: Session, 
        level_data: LevelCreate
    ):
    data = level_data.model_dump()

    new_level = Level(
        levelNo = data["levelNo"],
        levelDesc = data["levelDesc"],
        categoryId = data["categoryId"],
        cabinetid = data["cabinetid"],
        subid = data["subid"],
    )

    db.add(new_level)
    db.commit()
    db.refresh(new_level)
    return new_level


def update_level(
    db: Session,
    levelid: int,
    data: LevelUpdate
):
    level = fetch_level_by_id(db, levelid)

    if level is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"This level does not exist"
        )

    category = db.query(Category).filter(
        Category.categoryId == data.categoryId
    ).first()

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"The category does not exist"
        )

    sub_category = db.query(SubCategory).filter(
        SubCategory.subid == data.subid
    ).first()

    if sub_category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"The sub category does not exist"
        )
		
    cabinet = db.query(Cabinet).filter(
        Cabinet.cabinetid == data.cabinetid
    ).first()

    if cabinet is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"The cabinet does not exist"
        )

    update_data = data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(level, field, value)

    db.commit()
    db.refresh(level)

    return level


def delete_level(db: Session, levelid: int):
    level = fetch_level_by_id(db, levelid)

    if level is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"This level does not exist"
        )

    db.delete(level)
    db.commit()

    return level