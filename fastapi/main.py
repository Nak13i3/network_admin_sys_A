from fastapi import FastAPI
import db

app = FastAPI()

@app.post("/create_user")
async def create(username: str, password: str):
    await db.create_user(username, password)
    return "created"

@app.get("/read_user")
async def read():
    return await db.read_user()

@app.put("/update_user")
async def update(id: str, username: str, password: str):
    await db.update_user(id, username, password)
    return "updated"

@app.delete("/delete_user")
async def delete(id: str):
    await db.delete_user(id)
    return "deleted"