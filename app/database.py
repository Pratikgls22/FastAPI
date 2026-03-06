from motor.motor_asyncio import AsyncIOMotorClient

# MongoDB connection URL
MONGO_URL = "mongodb://localhost:27017"

# Create client
client = AsyncIOMotorClient(MONGO_URL)

# Create database
database = client.fastapi_db

# Create collection
product_collection = database.products

