from ..db import Base
from sqlalchemy import Column, String, Integer, Boolean, text
from sqlalchemy.orm import relationship
from sqlalchemy.types import TIMESTAMP



class Users(Base):
    __tablename__="users"
    id=Column(Integer, primary_key=True, nullable=False)
    firstName=Column(String, nullable=False)
    lastName=Column(String, nullable=False)
    email=Column(String, unique=True, nullable=False)
    username=Column(String, unique=True, nullable=False)
    online=Column(Boolean, nullable=False, server_default="true")
    created_at=Column(TIMESTAMP(timezone=True), nullable=False, server_default=text("now()"))
    posts=relationship("Posts", back_populates="owner")
    password=Column(String, nullable=False)