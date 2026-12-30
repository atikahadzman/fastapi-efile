import math
from sqlalchemy.orm import Query

def paginate(
    query: Query,
    page: int = 1,
    page_size: int = 10,
    max_page_size: int = 100
):
    page = max(page, 1)
    page_size = min(max(page_size, 1), max_page_size)

    total_records = query.order_by(None).count()
    total_pages = math.ceil(total_records / page_size)

    items = (
        query
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )

    pagination = {
        "current_page": page,
        "page_size": page_size,
        "total_records": total_records,
        "total_pages": total_pages,
        "has_next": page < total_pages,
        "has_previous": page > 1 and total_pages > 0,
    }

    return items, pagination