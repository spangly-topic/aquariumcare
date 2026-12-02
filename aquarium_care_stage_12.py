# === Stage 12: Постраничный вывод ===
# Project: AquariumCare
aquarium_pagination.py

from typing import List, Dict, Any


def build_pages(total: int, page_size: int) -> List[Dict[str, Any]]:
    if page_size <= 0:
        page_size = 10

    total_pages = (total + page_size - 1) // page_size
    pages: List[Dict[str, Any]] = []

    for page_number in range(1, total_pages + 1):
        start = (page_number - 1) * page_size
        end = min(start + page_size, total)
        pages.append({
            "page": page_number,
            "page_size": page_size,
            "total": total,
            "total_pages": total_pages,
            "has_next": page_number < total_pages,
            "has_prev": page_number > 1,
        })

    return pages


def paginate_items(items: List[Any], page: int, page_size: int) -> List[Any]:
    total = len(items)
    total_pages = (total + page_size - 1) // page_size

    if page < 1:
        page = 1
    if page > total_pages:
        page = total_pages

    start = (page - 1) * page_size
    end = min(start + page_size, total)

    return items[start:end]
