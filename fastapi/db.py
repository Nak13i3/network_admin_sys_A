import os
from bson import ObjectId
from pymongo import AsyncMongoClient

PROTOCOL = "mongodb"
USERNAME = "admin"
PASSWORD = "adminadmin"
HOST = "localhost"
PORT = 8129
DATABASE = "rathanak_database"

MONGO_URL = os.getenv("MONGO_URL", f"{PROTOCOL}://{USERNAME}:{PASSWORD}@{HOST}:{PORT}")

# create collection
async def create_collection():
    conn = AsyncMongoClient(MONGO_URL)
    try:
        if "users" not in await conn[DATABASE].list_collection_names():
            await conn[DATABASE].create_collection("users")
    finally:
        await conn.close()


async def create_user(username, password):
    conn = AsyncMongoClient(MONGO_URL)
    try:
        await conn[DATABASE]["users"].insert_one(
            {"username": username, "password": password})
    finally:
        await conn.close()


async def read_user():
    conn = AsyncMongoClient(MONGO_URL)
    try:
        result = await conn[DATABASE]["users"].find().to_list()
        for doc in result:
            doc["_id"] = str(doc["_id"])
        print(result)
        return result
    finally:
        await conn.close()


async def update_user(id, username, password):
    conn = AsyncMongoClient(MONGO_URL)
    try:
        await conn[DATABASE]["users"].update_one(
            {"_id": ObjectId(id)},
            {"$set": {"username": username, "password": password}})
    finally:
        await conn.close()


async def delete_user(id):
    conn = AsyncMongoClient(MONGO_URL)
    try:
        await conn[DATABASE]["users"].delete_one({"_id": ObjectId(id)})
    finally:
        await conn.close()

if __name__ == "__main__":
    import asyncio
    # asyncio.run(create_collection())
    # asyncio.run(create_user("aaaaaa", "aaaaaa"))
    # asyncio.run(create_user("bbbbbb", "bbbbbb"))
    asyncio.run(read_user())
    # asyncio.run(delete_user("paste_id_here"))
    # asyncio.run(update_user("paste_id_here", "zzzzzz", "zzzzzz"))
    print("success")