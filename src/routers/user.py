from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, EmailStr

router = APIRouter(prefix="/api/v1", tags=["user"])

_users: dict[str, dict] = {
    "i.i.ivanov@mail.com": {"id": 1, "name": "Ivan Ivanov", "email": "i.i.ivanov@mail.com"},
    "p.p.petrov@mail.com": {"id": 2, "name": "Petr Petrov", "email": "p.p.petrov@mail.com"},
}
_next_id = 3

class UserCreate(BaseModel):
    name: str
    email: EmailStr

@router.get("/user")
def get_user(email: str = Query(...)):
    user = _users.get(email)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.post("/user", status_code=201)
def create_user(payload: UserCreate):
    global _next_id
    if payload.email in _users:
        raise HTTPException(status_code=409, detail="User with this email already exists")
    user = {"id": _next_id, "name": payload.name, "email": payload.email}
    _users[payload.email] = user
    _next_id += 1
    return user["id"]

@router.delete("/user", status_code=204)
def delete_user(email: str = Query(...)):
    if email not in _users:
        raise HTTPException(status_code=404, detail="User not found")
    del _users[email]
    return None
