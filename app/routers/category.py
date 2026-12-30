import logging
import json
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.db.database import get_db
from app.schemas.category import CategoryCreate, CategoryUpdate, CategoryResponse, CategoryPaginationResponse
from app.services import category_service
from app.dependencies import get_db, require_role

router = APIRouter(
    prefix="/category", 
    tags=["category"],
    dependencies=[
        Depends(require_role("admin"))
    ]
)

# get all category
@router.get("", response_model=CategoryPaginationResponse)
def get_all_category(
    db: Session = Depends(get_db),
    page: int = 1,
    page_size: int = 10
):
    return category_service.fetch_all_category(db, page=page, page_size=page_size)


# get category by categoryId
@router.get("/{categoryId}", response_model=CategoryResponse)
def get_category_by_id(
    categoryId: int,
    db: Session = Depends(get_db)
):
    category_record = category_service.fetch_category_by_id(db, categoryId)

    if category_record is None:
        raise HTTPException(
            status_code=404,
            detail="Category record not found"
        )

    return category_record


# save category records
@router.post("/", response_model=CategoryResponse)
def create_category(
    category: CategoryCreate, 
    db: Session = Depends(get_db)
): 
    return category_service.create_category(db, category)



# update category
@router.put("/{categoryId}", response_model=CategoryResponse)
def update_category(
    categoryId: int,
    category_data: CategoryUpdate,
    db: Session = Depends(get_db)
):
    try:
        category = category_service.update_category(
            db, categoryId, category_data
        )

        if category is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Category record not found"
            )

        return category

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Category update failed due to a duplicate or invalid database value"
        )


# delete category 
@router.delete("/{categoryId}")
def delete_category(
    categoryId: int,
    db: Session = Depends(get_db)
):
    category = category_service.delete_category(db, categoryId)

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category record not found"
        )

    return {
        "message": "Category deleted successfully",
        "categoryId": categoryId
    }
