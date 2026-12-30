import logging
import json
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.db.database import get_db
from app.schemas.transaction import TransactionCreate, TransactionUpdate, TransactionResponse, TransactionPaginationResponse
from app.services import transaction_service
from app.dependencies import get_db, require_role

router = APIRouter(
    prefix="/transaction", 
    tags=["transaction"],
    dependencies=[
        Depends(require_role("admin", "staff"))
    ]
)

# get all transaction
@router.get("", response_model=TransactionPaginationResponse)
def get_all_transaction(
    db: Session = Depends(get_db),
    page: int = 1,
    page_size: int = 10
):
    return transaction_service.fetch_all_transaction(db, page=page, page_size=page_size)


# get transaction by transID
@router.get("/{transID}")
def get_transaction_by_id(
    transID: int,
    db: Session = Depends(get_db)
):
    transaction_record = transaction_service.fetch_transaction_by_id(db, transID)

    if transaction_record is None:
        raise HTTPException(
            status_code=404,
            detail="Transaction record not found"
        )

    return transaction_record


# save transaction records
@router.post("/", response_model=TransactionResponse)
def create_transaction(
    transaction: TransactionCreate, 
    db: Session = Depends(get_db)
):
    return transaction_service.create_transaction(db, transaction)


# update transaction
@router.put("/{transID}", response_model=TransactionResponse)
def update_transaction(
    transID: int,
    trans_data: TransactionUpdate,
    db: Session = Depends(get_db)
):
    try:
        transaction = transaction_service.update_transaction(
            db, transID, trans_data
        )

        if transaction is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Transaction record not found"
            )

        return transaction

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Transaction update failed due to a duplicate or invalid database value"
        )


# delete transaction 
@router.delete("/{transID}")
def delete_transaction(
    transID: int,
    db: Session = Depends(get_db)
):
    result = transaction_service.delete_transaction(db, transID)

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Transaction record not found"
        )

    return {
        "message": "Transaction deleted successfully",
        "transaction id": transID
    }

