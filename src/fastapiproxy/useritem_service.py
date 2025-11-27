# main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, List
import uvicorn

app = FastAPI()

# ----------------------------
# "Database" (in-memory dicts)
# ----------------------------
users_db: Dict[int, dict] = {}
items_db: Dict[int, dict] = {}

user_id_seq = 0
item_id_seq = 0


# ----------------------------
# Models
# ----------------------------
class UserCreate(BaseModel):
    name: str
    email: str


class UserUpdate(BaseModel):
    name: str | None = None
    email: str | None = None


class User(UserCreate):
    id: int


class ItemCreate(BaseModel):
    name: str
    description: str | None = None
    owner_id: int | None = None  # simple relation to User


class ItemUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    owner_id: int | None = None


class Item(ItemCreate):
    id: int


# ----------------------------
# Users CRUD
# ----------------------------
@app.post("/users", response_model=User)
def create_user(payload: UserCreate):
    global user_id_seq
    user_id_seq += 1
    user = User(id=user_id_seq, **payload.dict())
    users_db[user.id] = user.dict()
    return user


@app.get("/users", response_model=List[User])
def list_users():
    return list(User(**u) for u in users_db.values())


@app.get("/users/{user_id}", response_model=User)
def get_user(user_id: int):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    return User(**users_db[user_id])


@app.put("/users/{user_id}", response_model=User)
def update_user(user_id: int, payload: UserUpdate):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")

    stored = users_db[user_id]
    update_data = payload.dict(exclude_unset=True)
    stored.update(update_data)
    users_db[user_id] = stored
    return User(**stored)


@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    del users_db[user_id]
    return {"detail": "User deleted"}


# ----------------------------
# Items CRUD
# ----------------------------
@app.post("/items", response_model=Item)
def create_item(payload: ItemCreate):
    global item_id_seq
    item_id_seq += 1
    item = Item(id=item_id_seq, **payload.dict())
    items_db[item.id] = item.dict()
    return item


@app.get("/items", response_model=List[Item])
def list_items():
    return list(Item(**i) for i in items_db.values())


@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    return Item(**items_db[item_id])


@app.put("/items/{item_id}", response_model=Item)
def update_item(item_id: int, payload: ItemUpdate):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")

    stored = items_db[item_id]
    update_data = payload.dict(exclude_unset=True)
    stored.update(update_data)
    items_db[item_id] = stored
    return Item(**stored)


@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    del items_db[item_id]
    return {"detail": "Item deleted"}


def main() -> None:
    uvicorn.run(app, host="0.0.0.0", port=8000)


if __name__ == "__main__":
    main()
