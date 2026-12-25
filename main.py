from fastapi import FastAPI, Query, HTTPException
from data import menu as MENU
from models import *

tags_metadata = [
    {
        "name": "System",
        "description": "Health checks and API status endpoints.",
    },
    {
        "name": "Menu",
        "description": "Browse, search, and fetch restaurant menu items.",
    },
]

app = FastAPI(
    title="Restaurant Menu API",
    summary="REST API for browsing and filtering restaurant dishes.",
    description="Provides real-time access to menu items, pricing, availability, and category filtering.",
    version="1.0.0",
    contact={
        "name": "koolgokul22",
        "url": "https://github.com/koolgokul22",
    },
    license_info={
        "name": "MIT License",
        "url": "https://opensource.org/license/mit",
    },
     openapi_tags=tags_metadata,
)

@app.get(
    "/",
    tags=["System"],
    summary="API Welcome & Health Check",
    response_description="Basic service confirmation message",
    )
def get_root():
    return {"status":"OK", "message":"Welcome to Menu API😋"}


@app.get(
    "/menu",
    tags=["Menu"],
    summary="List All Menu Items",
    description="Returns all dishes. Optionally filter results by food category.",
    response_description="Filtered list of menu items with total count",
    response_model= MenuResponse,
    responses={
            404: {
               "model": ErrorResponse,
                "description": "Category does not exist",
            }
        } 
    )
def get_menu(category:str | None = Query(None, description="Filter menu by category (e.g., Dosa, Snacks, Chinese)",  examples=["Dosa"])):
    if category:
        filtered_by_category = [item for item in MENU if item.get("category").lower() == category.lower()]
        if not filtered_by_category:
            raise HTTPException(status_code=404, detail=f"Category {category} does not exist in our Menu 🤔")
        return MenuResponse(status="success", message=f"Menu Items with category {category} sent successfully", data=filtered_by_category, count=len(filtered_by_category))
    else:
        return MenuResponse(status="success", message="Menu Items sent successfully", data=MENU, count=len(MENU))
     
     
    
@app.get(
    "/menu/{menu_item_id}",
    tags=["Menu"],
    response_model=MenuItem,
    summary="Get Single Menu Item",
    description="Fetch complete details for a specific dish using its unique integer ID.",
    response_description="Detailed information for the requested menu item",
    responses={
        404: {
            "model": ErrorResponse,
            "description": "Menu item ID does not exist",
        }
    } 
    
    )
def get_menu_item_by_id(menu_item_id:int):
    menu_item = None
    for item in MENU:
        if item.get("id") == menu_item_id:
            return item
            #return MenuItem(**item)
    if not menu_item:
        raise HTTPException(status_code=404, detail=f"Menu item with {menu_item_id} was not found 😣")
    
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 