from app.database import product_collection
from app.schemas import ProductCreate
from bson.objectid import ObjectId


# Get All Product
async def get_all_products():
    products = []
    async for p in product_collection.find():
        p["id"] = str(p["_id"])
        del p["_id"]
        products.append(p)
    return products

# Get Product by ID
async def get_product_by_id(id: str):
    product = await product_collection.find_one({"_id": ObjectId(id)})
    if not product:
        return None
    product["id"] = str(product["_id"])
    del product["_id"]
    return product

# Create a new product
async def create_product(product: ProductCreate):
    result = await product_collection.insert_one(product.dict())
    return await get_product_by_id(str(result.inserted_id))