from fastapi import FastAPI,HTTPException
from app.crud import get_all_products, get_product_by_id, create_product
from app.schemas import ProductCreate

app = FastAPI()

@app.get("/products")
async def read_products():
    return await get_all_products()

@app.get("/product/{id}")
async def read_product(id: str):
    product = await get_product_by_id(id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@app.post("/product")
async def add_product(product: ProductCreate):
    # # Step 1: Check if product with same id already exists
    # for p in products:
    #     if p.id == product.id:
    #         # Agar exist karta hai → raise exception
    #         raise HTTPException(status_code=400, detail=f"Product with id {product.id} already exists")
    # Step 2: Append to products list
    product = await create_product(product)
    return product