from pymongo import MongoClient
from config.settings import Settings
setting = Settings()
uri = setting.DATABASE_URL
client = MongoClient(uri, tz_aware=True)
db = client[setting.DATABASE_NAME]

def get_collections(name:str):
    return db[name]