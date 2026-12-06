from pydantic import BaseModel, Field
from typing import Literal


type StatusType = Literal["success", "fail"]

class MenuItem(BaseModel):
    id:int = Field(gt=0, description="Unique menu item ID",examples=[1])
    name:str =  Field(description="Dish name", examples=["Masala Dosa"])
    description:str = Field(
        description="Short dish description",
        examples=["Crispy rice crepe stuffed with spiced potato filling"],
    )
    category:str = Field(
        description="Food category",
        examples=["Dosa", "Snacks", "Chinese"],
    )
    price:float = Field(gt=0, description="Price in INR", examples=[85.0])
    isAvailable:bool = Field(
        description="Whether the dish is currently in stock",
        examples=[True],
    )
    
    
    
class MenuResponse(BaseModel):
    status: StatusType = Field(examples=["success"])
    message: str = Field(examples=["Menu fetched successfully"])
    count: int = Field(ge=0, examples=[1])
    data: list[MenuItem]
    


class ErrorResponse(BaseModel):
    detail: str = Field(examples=["Menu item with ID 99 not found", "Category was not found or Category does not exists"])