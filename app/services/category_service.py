from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.models.category import Category
from app.schemas.category import CategoryCreate, CategoryUpdate, CategoryResponse, CategoryPaginationResponse
from app.utils.pagination import paginate

def fetch_all_category(
    db: Session, 
    page: int = 1, 
    page_size: int = 10
):
    query = (
        db.query(Category)
        .order_by(Category.categoryId.desc())
    )

    items, pagination = paginate(
        query,
        page=page,
        page_size=page_size
    )

    return {
        "data": items, 
        "pagination": pagination
    }

def fetch_category_by_id(db: Session, categoryId: int):
    return (
        db.query(Category)
        .filter(Category.categoryId == categoryId)
        .first()
    )


def create_category(db: Session, category_data: CategoryCreate):
    data = category_data.model_dump()

    new_category = Category(
        categoryCode=data["categoryCode"],
        categoryName=data["categoryName"],
    )

    db.add(new_category)
    db.commit()
    db.refresh(new_category)
    return new_category


def update_category(
    db: Session,
    categoryId: int,
    category_data: CategoryUpdate
):
    category = fetch_category_by_id(db, categoryId)

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"This category does not exist"
        )

    update_data = category_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(category, field, value)

    db.commit()
    db.refresh(category)

    return category


def delete_category(db: Session, categoryId: int):
    category = fetch_category_by_id(db, categoryId)

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"This category does not exist"
        )

    db.delete(category)
    db.commit()

    return category