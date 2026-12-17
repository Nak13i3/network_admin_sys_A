import os
from bson import ObjectId
from pymongo import MongoClient

DATABASE = "rathanak_database"

# Inside Docker, use the compose service name "mongodb" and the internal port 27017.
# docker-compose.yaml can override this with the MONGO_URL environment variable.
MONGO_URL = os.getenv(
    "MONGO_URL",
    "mongodb://admin:adminadmin@mongodb:27017/?authSource=admin",
)

client = MongoClient(MONGO_URL, serverSelectionTimeoutMS=5000)
db = client[DATABASE]


# create collection
def create_collection(name: str):
    if name not in db.list_collection_names():
        db.create_collection(name)


def create_user(username: str, password: str):
    result = db["users"].insert_one({"username": username, "password": password})
    print("created")
    return str(result.inserted_id)


def read_user():
    result = []
    for doc in db["users"].find():
        doc["_id"] = str(doc["_id"])  # ObjectId is not JSON serializable
        result.append(doc)
    print("readed")
    return result


def update_user(id, username, password):
    db["users"].update_one(
        {"_id": ObjectId(id)},
        {"$set": {"username": username, "password": password}},
    )
    print("updated")


def delete_user(id):
    db["users"].delete_one({"_id": ObjectId(id)})
    print("deleted")


if __name__ == "__main__":
    create_collection("users")
    # create_user("rathanak", "adminadmin")
    # read_user()
    # delete_user("64a7f8c9f1e4b2c3d4e5f6a7")
    # update_user("64a7f8c9f1e4b2c3d4e5f6a7", "new_username", "new_password")
    print(db.list_collection_names())