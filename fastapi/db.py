import os
from bson import ObjectId
from pymongo import MongoClient

client = MongoClient(os.getenv("MONGO_URL"))
db = client["rathanak_database"]

def create_collection(name: str):
    collections = db.list_collection_names()
    if name not in collections:
        db.create_collection(name)

def create_user(username: str, password: str):
    db["user"].insert_one({
        "username": username,
        "password": password
    })
    print("created")

def read_user():
    result = []
    for doc in db["user"].find():
        result.append(doc)
    print("read")
    return result


def delete_user(id):
    db["user"].delete_one({
        "_id": ObjectId(id),
    })
    print("deleted")


def update_user(id, username, password):
    db["user"].update_one({
        "_id": ObjectId(id),
    }, {
        "$set": {
            "username": username,
            "password": password
        }
    })
    print("updated")


if __name__ == "__main__":
    create_collection("user")
    print(db.list_collection_names())