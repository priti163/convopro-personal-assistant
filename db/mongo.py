from pymongo import MongoClient
from pymongo.collection import Collection

from config.settings import Settings


settings = Settings()


# Create MongoDB client
_client = MongoClient(
    settings.MONGO_DB_URI,
    tz_aware=True,
    serverSelectionTimeoutMS=5000,
)

# Select database
_db = _client[settings.MONGO_DB_NAME]


def get_collection(name: str) -> Collection:
    """
    Return a MongoDB collection by name.
    """
    return _db[name]