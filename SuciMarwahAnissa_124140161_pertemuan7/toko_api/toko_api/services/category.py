from typing import List, Optional
from ..models.category import Category

class CategoryService:
    """Service for category operations."""

    @staticmethod
    def get_all_categories(dbsession) -> List[Category]:
        return dbsession.query(Category).filter(Category.is_active == True).all()

    @staticmethod
    def get_category_by_id(dbsession, category_id: int) -> Optional[Category]:
        return dbsession.get(Category, category_id)

    @staticmethod
    def create_category(dbsession, data: dict) -> Category:
        category = Category(**data)
        dbsession.add(category)
        dbsession.flush()
        return category