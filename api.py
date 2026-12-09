from fastapi import FastAPI, HTTPException
import uvicorn
from config import *
from models import *
from response_models import *

app = FastAPI(
    title="yourtitle",
    description="pracAPI",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)


@app.get("/users/select/{user_id}")
async def get_users(user_id: int):
    try:
        with DBSettings.get_session() as conn:
            user = conn.query(User).filter(User.id == user_id).first()
            if user is None:
                raise HTTPException(status_code=404, detail="User not found")
            return user
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=404, detail="User not found")


@app.post("/users/add", response_model=UserCreate)
async def add_users(user_name: str, user_role: str):
    user = UserCreate(name=user_name, role=user_role)
    with DBSettings.get_session() as conn:
        roleDB = conn.query(Role).filter(Role.name == user.role).first()
        if roleDB is None:
            raise HTTPException(status_code=404, detail="We haven't this role")
        else:
            new_user = User(name=user.name, role_id=roleDB.id)
            conn.add(new_user)
            conn.commit()
            print("Успешно")
            return user


@app.put("/users/update/{user_id}")
async def update_users(user_id: int, user_name: str | None = None, user_role: str | None = None):
    with DBSettings.get_session() as conn:
        user = conn.query(User).filter(User.id == user_id).first()
        if user is None:
            raise HTTPException(status_code=404, detail="User not found")
        if user_name is not None:
            user.name = user_name
        if user_role is not None:
            roleDB = conn.query(Role).filter(Role.name == user_role).first()
            if roleDB is None:
                raise HTTPException(status_code=404, detail="We haven't this role")
            user.role_id = roleDB.id
        conn.commit()
        conn.refresh(user)
        return user


@app.delete("/users/delete/{user_id}")
async def delete_users(user_id: int):
    with DBSettings.get_session() as conn:
        user = conn.query(User).filter(User.id == user_id).first()
        if user is None:
            raise HTTPException(status_code=404, detail="User not found")
        conn.delete(user)
        conn.commit()
        return {"detail": "User deleted"}


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)