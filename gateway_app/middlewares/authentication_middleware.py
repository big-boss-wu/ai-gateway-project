# gateway_app/middlewares/authentication_middleware.py

from fastapi import Request, status
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from gateway_app.core.security import verify_token

# 定义一些不需要进行 token 验证的“白名单”路径
# ！！！在这里添加 /login ！！！
EXCLUDED_PATHS = ["/docs", "/openapi.json", "/health", "/", "/login"]


class AuthenticationMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # 检查当前请求路径是否在白名单中
        if request.url.path in EXCLUDED_PATHS:
            response = await call_next(request)
            return response

        # 从请求头中提取 token
        auth_header = request.headers.get("Authorization")
        if not auth_header:
            return JSONResponse(
                status_code=status.HTTP_401_UNAUTHORIZED,
                content={"detail": "Authorization header missing"},
                headers={"WWW-Authenticate": "Bearer"},
            )

        # Token 必须以 "Bearer " 开头
        parts = auth_header.split()
        if parts[0].lower() != "bearer" or len(parts) != 2:
            return JSONResponse(
                status_code=status.HTTP_401_UNAUTHORIZED,
                content={"detail": "Invalid authorization header format"},
                headers={"WWW-Authenticate": "Bearer"},
            )

        token = parts[1]

        try:
            # 验证 token
            payload = verify_token(token)
            # 验证成功后，可以将用户信息附加到 request state 中，供后续端点使用
            request.state.user = payload
        except Exception as e:
            # 如果 verify_token 抛出 HTTPException，直接返回它
            if hasattr(e, "status_code"):
                return JSONResponse(
                    status_code=e.status_code,
                    content={"detail": e.detail},
                    headers=e.headers,
                )
            # 其他未知错误
            return JSONResponse(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                content={"detail": "An unexpected error occurred"},
            )

        response = await call_next(request)
        return response