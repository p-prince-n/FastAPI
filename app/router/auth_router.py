from fastapi import APIRouter, status, Response, Request, Depends,HTTPException
from ..db import get_db
from ..Schema.user_scheme import OutUser, CreateUser, Login
from sqlalchemy.orm import Session
from ..models.auth_model import Users
from ..utils import pass_to_hash
from ..oauth import verify_token, generate_access_token


router=APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/signup", status_code=status.HTTP_201_CREATED, response_model=OutUser)
def create_user(user_data: CreateUser,response: Response , db:Session=Depends(get_db)) -> Users:
    hash_pass=pass_to_hash(password= user_data.password)
    user_data.password=hash_pass
    data=Users(**user_data.dict())
    db.add(data)
    db.commit()
    db.refresh(data)
    token=generate_access_token({"user_id": data.id})
    response.set_cookie(
        key="jwt_token",
        value=token,
        max_age= 1800,
        secure=False,
        httponly=True,
        samesite="lax"
    )
    return data


@router.post("/login", status_code=status.HTTP_200_OK, response_model=OutUser)
def login_user(user_data: Login ,response: Response , db:Session=Depends(get_db)) -> Users:
    user=None
    if user_data.username:
        user=db.query(Users).filter(Users.username == user_data.username).first()
    elif user_data.email:
        user=db.query(Users).filter(Users.email==user_data.email).first()
    if not user:
        return HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Username or email is required !!!!")
    token=generate_access_token({"user_id": user.id})
    response.set_cookie(
        key="jwt_token",
        value=token,
        max_age= 1800,
        secure=False,
        httponly=True,
        samesite="lax"
    )
    return user

@router.get("/me", status_code=status.HTTP_200_OK, response_model=OutUser)
def get_me(req:Request, db:Session=Depends(get_db)):
    user_id=req.state.user.get("user_id")
    if not user_id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="you are not allowed")
    user=db.query(Users).filter(Users.id==user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User not found for this id {user_id}")
    return user