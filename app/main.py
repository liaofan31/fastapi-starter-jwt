from datetime import timedelta
from typing import Annotated, Optional

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

from .core.security import (
    create_access_token,
    get_password_hash,
    get_username_from_token,
    verify_password,
)
from .schemas.auth import Token
from .schemas.user import User, UserInDB

# Demo in-memory user store
fake_users_db: dict[str, UserInDB] = {}

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")
app = FastAPI(title="FastAPI JWT Starter")


def get_user(username: str) -> Optional[UserInDB]:
    return fake_users_db.get(username)


def authenticate_user(username: str, password: str) -> Optional[UserInDB]:
    user = get_user(username)
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/auth/register", response_model=User)
async def register(user: User, password: str):
    if user.username in fake_users_db:
        raise HTTPException(status_code=400, detail="Username already exists")
    hashed = get_password_hash(password)
    in_db = UserInDB(**user.model_dump(), hashed_password=hashed)
    fake_users_db[user.username] = in_db
    return user


@app.post("/auth/token", response_model=Token)
async def login_for_access_token(form_data: Annotated[OAuth2PasswordRequestForm, Depends()]):
    user = authenticate_user(form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect username or password"
        )
    access_token = create_access_token(subject=user.username, expires_delta=timedelta(minutes=60))
    return Token(access_token=access_token)


async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]) -> UserInDB:
    username = get_username_from_token(token)
    if not username:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    user = get_user(username)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
    return user


@app.get("/me", response_model=User)
async def read_me(current_user: Annotated[UserInDB, Depends(get_current_user)]):
    return User(**current_user.model_dump(exclude={"hashed_password"}))
