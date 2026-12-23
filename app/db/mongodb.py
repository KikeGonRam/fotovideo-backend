from motor.motor_asyncio import AsyncIOMotorClient

from app.core.settings import DATABASE_NAME, MONGO_URI

client: AsyncIOMotorClient | None = None
db = None


def init_db():
    global client, db
    if client is None:
        client = AsyncIOMotorClient(MONGO_URI)
        db = client[DATABASE_NAME]
    return db


def get_db():
    if db is None:
        return init_db()
    return db
