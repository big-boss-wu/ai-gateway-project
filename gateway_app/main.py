# gateway_app/main.py
from fastapi import FastAPI
from gateway_app.core.config import settings
from gateway_app.middlewares.logging_middleware import LoggingMiddleware
from gateway_app.middlewares.authentication_middleware import AuthenticationMiddleware # 1. 导入新中间件
from gateway_app.api.endpoints import default

app = FastAPI(
    title=settings.PROJECT_NAME,
    version="1.0.0"
)

# 2. 注册中间件 (注意顺序)
# 日志中间件在最外层，可以记录所有请求，包括那些因认证失败被拒绝的请求
app.add_middleware(LoggingMiddleware)
# 认证中间件在第二层，负责保护内部接口
app.add_middleware(AuthenticationMiddleware)

# 包含 API 路由
app.include_router(default.router, tags=["Default"])