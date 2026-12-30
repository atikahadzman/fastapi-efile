from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.models.cabinet import Cabinet
from app.models.category import Category
from app.models.file import File
from app.models.level import Level
from app.models.sub_category import SubCategory
from app.models.staff import Staff
from app.models.transaction import Transaction
from app.schemas.transaction import TransactionCreate, TransactionUpdate
from app.schemas.dateformat import DateFormat
from app.utils.pagination import paginate

def fetch_all_transaction(
    db: Session,
    page: int = 1,
    page_size: int = 10
):
    transactions = (
        db.query(
            Transaction,
            Staff.staffName.label("staffName"),
            File.fileNo.label("fileNo"),
            File.fileName.label("fileName"),
            Level.levelNo.label("levelNo"),
            Cabinet.cabinetNo.label("cabinetNo"),
            SubCategory.subName.label("subName"),
            Category.categoryCode.label("categoryCode"),
            Category.categoryName.label("categoryName"),
        )
        .select_from(Transaction)
        .outerjoin(
            Staff,
            Transaction.staffId == Staff.staffId
        )
        .outerjoin(
            File,
            Transaction.fileId == File.fileId
        )
        .outerjoin(
            Level,
            Transaction.levelid == Level.cabinetid
        )
        .outerjoin(
            Cabinet,
            Transaction.cabinetid == Cabinet.cabinetid
        )
        .outerjoin(
            SubCategory,
            Transaction.subid == SubCategory.subid
        )
        .outerjoin(
            Category,
            Transaction.categoryId == Category.categoryId
        )
        .order_by(Transaction.transID.desc())
    )

    rows, pagination = paginate(transactions, page, page_size)

    data = [
        {
            "transID": t.transID,
            "staffId": t.staffId,
            "staffName": staff_name,
            "categoryName": categoryName,
            "categoryCode": categoryCode,
            "categoryId": t.categoryId,
            "cabinetNo": cabinetNo,
            "cabinetid": t.cabinetid,
            "levelNo": levelNo,
            "levelid": t.levelid,
            "fileId": t.fileId,
            "fileNo": file_no,
            "fileName": file_name,
            "fileDateTaken": DateFormat(t.fileDateTaken),
            "fileDateReturn": DateFormat(t.fileDateReturn),
            "fileTransStatus": t.fileTransStatus,
            "subName": subName,
            "subid": t.subid
        }
        for t, 
            staff_name, 
            file_no, 
            file_name, 
            levelNo, 
            cabinetNo, 
            subName, 
            categoryCode,
            categoryName
            in transactions
    ]

    return {
        "data": data, 
        "pagination": pagination
    }


def fetch_transaction_by_id(db: Session, transID: int):
    return (
        db.query(Transaction)
        .filter(Transaction.transID == transID)
        .first()
    )


def create_transaction(
        db: Session, 
        transaction_data: TransactionCreate
    ):
    data = transaction_data.model_dump()

    fileExist = db.query(File).filter(File.fileId == transaction_data.fileId).first()

    if fileExist is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"The file does not exist"
        )

        
    transaction = Transaction(
        staffId = data["staffId"],
        categoryId = data["categoryId"],
        cabinetid = data["cabinetid"],
        levelid = data["levelid"],
        fileId = data["fileId"],
        fileDateTaken = data["fileDateTaken"],
        fileDateReturn = data["fileDateReturn"],
        fileTransStatus = data["fileTransStatus"],
        subid = data["subid"],
    )

    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    return transaction


def update_transaction(
    db: Session,
    transID: int,
    data: TransactionUpdate
):
    transaction = fetch_transaction_by_id(db, transID)

    if transaction is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"This transaction does not exist"
        )

    # check if category exist
    if data.categoryId is not None:
        category = db.query(Category).filter(
            Category.categoryId == data.categoryId
        ).first()
        
        if category is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"The category does not exist"
            )

    # check if sub category exist
    if data.subid is not None:
        sub_category = db.query(SubCategory).filter(
            SubCategory.subid == data.subid
        ).first()

        if sub_category is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"The sub category does not exist"
            )
	
    # check if cabinet exist
    if data.cabinetid is not None:
        cabinet = db.query(Cabinet).filter(
            cabinet.cabinetid == data.cabinetid
        ).first()

        if cabinet is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"The cabinet does not exist"
            )

    update_data = data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(transaction, field, value)

    db.commit()
    db.refresh(transaction)
    return fetch_transaction_by_id(db, transID)


def delete_transaction(db: Session, transID: int):
    transaction = fetch_transaction_by_id(db, transID)

    if transaction is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"This transaction does not exist"
        )

    db.delete(transaction)
    db.commit()

    return transaction