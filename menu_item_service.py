from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from model import MenuItem
from exceptions import MenuItemNotFoundError, DuplicateDishCodeError


def create_menu_item_service(db: Session, item_data: dict) -> MenuItem:
    new_item = MenuItem(**item_data)
    try:
        db.add(new_item)
        db.commit()
        db.refresh(new_item)
    except IntegrityError:
        db.rollback()
        raise DuplicateDishCodeError("dish_code đã tồn tại trong hệ thống")

    return new_item


def get_all_menu_items_service(db: Session):
    return db.query(MenuItem).all()


def get_menu_item_by_id_service(db: Session, item_id: int) -> MenuItem:
    item = db.query(MenuItem).filter(MenuItem.id == item_id).first()
    if item is None:
        raise MenuItemNotFoundError("Menu item not found")
    return item


def update_menu_item_service(db: Session, item_id: int, update_data: dict) -> MenuItem:
    item = db.query(MenuItem).filter(MenuItem.id == item_id).first()
    if item is None:
        raise MenuItemNotFoundError("Menu item not found")

    try:
        for field, value in update_data.items():
            setattr(item, field, value)
        db.commit()
        db.refresh(item)
    except IntegrityError:
        db.rollback()
        raise DuplicateDishCodeError("dish_code đã tồn tại trong hệ thống")

    return item


def delete_menu_item_service(db: Session, item_id: int) -> None:
    item = db.query(MenuItem).filter(MenuItem.id == item_id).first()
    if item is None:
        raise MenuItemNotFoundError("Menu item not found")

    try:
        db.delete(item)
        db.commit()
    except IntegrityError:
        db.rollback()
        raise
