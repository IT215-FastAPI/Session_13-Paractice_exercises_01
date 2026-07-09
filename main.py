from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from sqlalchemy.orm import Session

from database import get_db
from response_utils import build_response
from exceptions import MenuItemNotFoundError, DuplicateDishCodeError
from schemas import MenuItemCreate, MenuItemUpdate, MenuItemResponse
import menu_item_service

app = FastAPI(title="Catering Menu Management API")


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return build_response(
        status_code=exc.status_code,
        message=exc.detail,
        error="Not Found" if exc.status_code == 404 else True,
        data=None,
        path=str(request.url.path),
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return build_response(
        status_code=422,
        message="Dữ liệu không hợp lệ",
        error=exc.errors(),
        data=None,
        path=str(request.url.path),
    )


@app.post("/menu-items")
def create_menu_item(item: MenuItemCreate, request: Request, db: Session = Depends(get_db)):
    try:
        new_item = menu_item_service.create_menu_item_service(db, item.model_dump())
    except DuplicateDishCodeError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    return build_response(
        status_code=201,
        message="Thêm món ăn thành công",
        error=None,
        data=MenuItemResponse.model_validate(new_item),
        path=str(request.url.path),
    )


@app.get("/menu-items")
def get_menu_items(request: Request, db: Session = Depends(get_db)):
    items = menu_item_service.get_all_menu_items_service(db)
    return build_response(
        status_code=200,
        message="Lấy danh sách món ăn thành công",
        error=None,
        data=[MenuItemResponse.model_validate(item) for item in items],
        path=str(request.url.path),
    )


@app.get("/menu-items/{item_id}")
def get_menu_item(item_id: int, request: Request, db: Session = Depends(get_db)):
    try:
        item = menu_item_service.get_menu_item_by_id_service(db, item_id)
    except MenuItemNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))

    return build_response(
        status_code=200,
        message="Lấy thông tin món ăn thành công",
        error=None,
        data=MenuItemResponse.model_validate(item),
        path=str(request.url.path),
    )


@app.put("/menu-items/{item_id}")
def update_menu_item(item_id: int, item: MenuItemUpdate, request: Request, db: Session = Depends(get_db)):
    try:
        updated_item = menu_item_service.update_menu_item_service(
            db, item_id, item.model_dump(exclude_unset=True)
        )
    except MenuItemNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    except DuplicateDishCodeError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    return build_response(
        status_code=200,
        message="Cập nhật món ăn thành công",
        error=None,
        data=MenuItemResponse.model_validate(updated_item),
        path=str(request.url.path),
    )


@app.delete("/menu-items/{item_id}")
def delete_menu_item(item_id: int, request: Request, db: Session = Depends(get_db)):
    try:
        menu_item_service.delete_menu_item_service(db, item_id)
    except MenuItemNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))

    return build_response(
        status_code=200,
        message="Xóa món ăn thành công",
        error=None,
        data=None,
        path=str(request.url.path),
    )
