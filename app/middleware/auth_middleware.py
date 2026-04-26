from typing import Awaitable

from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from fastapi import Request, Response, status
from starlette.responses import JSONResponse
from ..oauth import verify_token

AUTH_ROUTE = "/auth"

PUBLIC_ROUTES=[
    "/",
    f"{AUTH_ROUTE}/login",
    f"{AUTH_ROUTE}/signup",
    "/docs",
    "/openapi.json"
]



class AuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> (Response | JSONResponse | Awaitable[Response]):
        if request.url.path in PUBLIC_ROUTES:
            return await call_next(request)
        token=request.cookies.get("jwt_token")
        print(token)
        if not token:
            return JSONResponse({"mag": "Token is required"},status_code=status.HTTP_400_BAD_REQUEST)
        try:
            payload=verify_token(data=token)
            if not payload:
                return JSONResponse({"mag": "Invalid Token"},status_code=status.HTTP_400_BAD_REQUEST)
            if not payload.get("user_id"):
                return JSONResponse({"mag": " Token Expired"},status_code=status.HTTP_400_BAD_REQUEST)
            request.state.user=payload
        except Exception as e:
            return JSONResponse({"error": f"error {e.__str__}"},status_code=status.HTTP_400_BAD_REQUEST)
        return await call_next(request)