from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.models.category import Category
from app.models.cabinet import Cabinet
from app.models.sub_category import SubCategory
from app.schemas.cabinet import CabinetCreate, CabinetUpdate

def fetch_all_cabinet(db: Session):
    return db.query(Cabinet).all()


def fetch_cabinet_by_id(db: Session, cabinetid: int):
    return (
        db.query(Cabinet)
        .filter(Cabinet.cabinetid == cabinetid)
        .first()
    )


def create_cabinet(
        db: Session, 
        cabinet_data: CabinetCreate
    ):
    data = cabinet_data.model_dump()

    new_cabinet = Cabinet(
        cabinetNo = data["cabinetNo"],
        cabinetDesc = data["cabinetDesc"],
        categoryId = data["categoryId"],
        subid = data["subid"],
    )

    db.add(new_cabinet)
    db.commit()
    db.refresh(new_cabinet)
    return new_cabinet


def update_cabinet(
    db: Session,
    cabinetid: int,
    data: CabinetUpdate
):
    cabinet = fetch_cabinet_by_id(db, cabinetid)

    if cabinet is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"This cabinet does not exist"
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

    update_data = data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(cabinet, field, value)

    db.commit()
    db.refresh(cabinet)

    return cabinet



def delete_cabinet(db: Session, cabinetid: int):
    cabinet = fetch_cabinet_by_id(db, cabinetid)

    if cabinet is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"This cabinet does not exist"
        )

    db.delete(cabinet)
    db.commit()

    return cabinet