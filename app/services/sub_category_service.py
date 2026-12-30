import math
from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.models.sub_category import SubCategory
from app.models.category import Category
from app.schemas.sub_category import SubCategoryCreate, SubCategoryUpdate

def fetch_all_sub_category(
    db: Session,
    page: int = 1,
    page_size: int = 10
):
    page = max(page, 1)
    page_size = max(page_size, 1)
    offset = (page - 1) * page_size
    total_records = db.query(SubCategory).count()

    sub_category = (
        db.query(
            SubCategory, 
            Category.categoryCode.label("categoryCode"),
            Category.categoryName.label("categoryName"),
        )
        .select_from(SubCategory)
        .outerjoin(
            Category,
            Category.categoryId == SubCategory.categoryId
        )
        .order_by(SubCategory.subid.desc())
        .offset(offset)
        .limit(page_size)
        .all()
    )
    
    result = [
        {
            "subid": s.subid,
            "subName": s.subName,
            "categoryCode": categoryCode,
            "categoryName": categoryName,
        }
        for s, categoryCode, categoryName in sub_category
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


def fetch_sub_category_by_id(db: Session, subid: int):
    return (
        db.query(SubCategory)
        .filter(SubCategory.subid == subid)
        .first()
    )


def create_sub_category(
        db: Session, 
        sub_data: SubCategoryCreate
    ):
    data = sub_data.model_dump()

    new_sub_category = SubCategory(
        subName=data["subName"],
        categoryId=data["categoryId"],
    )

    db.add(new_sub_category)
    db.commit()
    db.refresh(new_sub_category)
    return new_sub_category


def update_sub_category(
    db: Session,
    subid: int,
    sub_data: SubCategoryUpdate
):
    sub_category = fetch_sub_category_by_id(db, subid)

    if sub_category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"This sub category does not exist"
        )

    category = db.query(Category).filter(
        Category.categoryId == sub_data.categoryId
    ).first()

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"The category does not exist"
        )

    update_data = sub_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(sub_category, field, value)

    db.commit()
    db.refresh(sub_category)

    return sub_category



def delete_sub_category(db: Session, subid: int):
    sub_category = fetch_sub_category_by_id(db, subid)

    if sub_category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"This sub category does not exist"
        )

    db.delete(sub_category)
    db.commit()

    return sub_category