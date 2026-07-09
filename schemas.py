from typing import Literal, Optional
from pydantic import BaseModel, Field, field_validator

ALLOWED_STATUS = ("AVAILABLE", "OUT_OF_STOCK")


class MenuItemCreate(BaseModel):
    dish_code: str = Field(..., min_length=1, max_length=50)
    dish_name: str = Field(..., min_length=1, max_length=100)
    calorie_count: int = Field(..., gt=0)
    price: float = Field(..., gt=0)
    status: Literal["AVAILABLE", "OUT_OF_STOCK"] = "AVAILABLE"

    @field_validator("dish_name")
    @classmethod
    def dish_name_not_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("dish_name không được để rỗng")
        return value


class MenuItemUpdate(BaseModel):
    dish_code: Optional[str] = Field(None, min_length=1, max_length=50)
    dish_name: Optional[str] = Field(None, min_length=1, max_length=100)
    calorie_count: Optional[int] = Field(None, gt=0)
    price: Optional[float] = Field(None, gt=0)
    status: Optional[Literal["AVAILABLE", "OUT_OF_STOCK"]] = None

    @field_validator("dish_name")
    @classmethod
    def dish_name_not_blank(cls, value: Optional[str]) -> Optional[str]:
        if value is not None and not value.strip():
            raise ValueError("dish_name không được để rỗng")
        return value


class MenuItemResponse(BaseModel):
    id: int
    dish_code: str
    dish_name: str
    calorie_count: int
    price: float
    status: str

    class Config:
        from_attributes = True
