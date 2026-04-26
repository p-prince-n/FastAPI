from ..db import Base
from sqlalchemy import Column, String, Integer, text, ForeignKey
from sqlalchemy.types import TIMESTAMP
from .auth_model import Users
from sqlalchemy.orm import relationship


class Posts(Base):
    __tablename__="posts"
    id=Column(Integer, primary_key=True, nullable=False)
    title=Column(String, nullable=False)
    content=Column(String, nullable=False)
    user_id=Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    owner=relationship("Users", back_populates="posts")
    created_at=Column(TIMESTAMP(timezone=True), nullable=False, server_default=text("now()"))