from fastapi import FastAPI, status
from .db import Base, engine
from .middleware.auth_middleware import AuthMiddleware
from .router.auth_router import router as AuthRouter
from .router.post_router import router as PostRouter
# from .models import auth_model as model
from .models import post_model

app=FastAPI()

Base.metadata.create_all(bind=engine)

app.add_middleware(AuthMiddleware)



app.include_router(AuthRouter)
app.include_router(PostRouter)



