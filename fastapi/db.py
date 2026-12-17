import os
from bson import ObjectId
from pymongo import MongoClient

PROTOCOL = "mongodb"
USERNAME = "admin"
PASSWORD = "adminadmin"
HOST = "localhost"
PORT = 8129
DATABASE = "rathanak_database"

client = MongoClient(f"{PROTOCOL}://{USERNAME}:{PASSWORD}@{HOST}:{PORT}")
db = client[DATABASE]

# create collection
def create_collection(name: str):
    if name not in db.list_collection_names():
        db.create_collection(name)

def create_user(username: str, password: str):
    db["users"].insert_one({"username": username, "password": password})
    print("created")


def read_user():
    result = []
    for doc in db["users"].find():
        result.append(doc)
    print("readed")
    return result

def update_user(id, username, password):
    db["users"].update_one(
        {"_id": ObjectId(id)},
        {"$set": {"username": username, "password": password}})
    print("updated")

def delete_user(id):
    db["users"].delete_one({"_id": ObjectId(id)})
    print("deleted")

if __name__ == "__main__":
    # create_collection("users")
    # create_user("rathanak", "adminadmin")
    # read_user()
    # delete_user("64a7f8c9f1e4b2c3d4e5f6a7")
    # update_user("64a7f8c9f1e4b2c3d4e5f6a7", "new_username", "new_password")
    print(db.list_collection_names())