import uuid
from datetime import datetime, timezone
from db.connection import get_collections
from pymongo import DESCENDING

conversations = get_collections("conversations")
conversations.create_index([("last_interacted", DESCENDING)])

def new_id():
    return str(uuid.uuid4())

def now_utc():
    return datetime.now(timezone.utc)

def create_conversations(title,role,content):
    conv_id = new_id()
    ts = now_utc()
    doc = {
        "_id":conv_id,
        "title": title or "Untitled Conversation",
        "message":[],
        "last_interacted":ts
    }
    if role and content:
        doc["message"].append({"role":role,"content":content,"ts":ts})
    conversations.insert_one(doc)
    return conv_id

def add_messages(conv_id,role,content):
    ts = now_utc()
    message = {
        "role":role,
        "content": content,
        "ts": ts
    }
    res = conversations.update_one({ "_id": conv_id },
    { 
        "$set": { "last_interacted": ts },
        "$push": { "message": message }
    }
    )
    return res.matched_count==1

def get_conversations(conv_id):
    ts=now_utc()
    doc = conversations.find_one_and_update(
        {"_id": conv_id},
        {"$set": {"last_interacted": ts}},
        return_document=True,
    )
    return doc

def get_all_conversations():
    res = conversations.find({}, { "title": 1}).sort("last_interacted", DESCENDING)
    return {doc["_id"]: doc["title"] for doc in res}