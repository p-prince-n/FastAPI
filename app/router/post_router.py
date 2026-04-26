from fastapi import APIRouter, status, Response, Request, Depends, HTTPException
from ..models.post_model import Posts as PostModel
from ..Schema.post_scheme import CreatePost, PostOut, UpdatePost
from ..db import get_db
from sqlalchemy.orm import Session
from typing import List

router=APIRouter(prefix="/posts", tags=["Posts"])

@router.post("/create", status_code=status.HTTP_201_CREATED, response_model=PostOut)
def create_post(post_data:CreatePost, req:Request , db:Session=Depends(get_db)) -> PostModel:
    user_id=req.state.user.get("user_id")
    if not user_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="login first")
    post=PostModel(**post_data.dict(), user_id=user_id)
    db.add(post)
    db.commit()
    db.refresh(post)
    return post


@router.get("/all", status_code=status.HTTP_201_CREATED, response_model=List[PostOut])
def get_all_post(db:Session=Depends(get_db)) -> List[PostOut]:
    posts=db.query(PostModel).all()
    return posts

@router.put("/update/{id}", status_code=status.HTTP_200_OK, response_model=PostOut)
def update_post(id:int, post_data:UpdatePost, req:Request, db:Session=Depends(get_db)) -> PostOut:
    user_id=req.state.user.get("user_id")
    if not user_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="login first")
    post=db.query(PostModel).filter(PostModel.id==id)
    post_db_data=post.first()
    if not post_db_data:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="provide valid id")
    if post_db_data.user_id!=user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="you are not allowed to update this post")
    post.update(post_data.dict(), synchronize_session="auto")
    db.commit()
    db.refresh(post_db_data)
    return post_db_data


@router.delete("/delete/{id}", status_code=status.HTTP_204_NO_CONTENT)
def update_post(id:int, req:Request, db:Session=Depends(get_db)):
    user_id=req.state.user.get("user_id")
    if not user_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="login first")
    post=db.query(PostModel).filter(PostModel.id==id)
    post_db_data=post.first()
    if not post_db_data:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="provide valid id")
    if post_db_data.user_id!=user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="you are not allowed to delete this post")
    post.delete(synchronize_session="auto")
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)