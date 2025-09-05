# gateway_app/api/endpoints/default.py
from fastapi import APIRouter, Request, Body
from gateway_app.schemas.query import AIQueryRequest
from gateway_app.core.security import create_access_token  # 导入创建 token 的函数
from datetime import timedelta

router = APIRouter()


# --- 新增: 登录并获取 Token 的端点 ---
@router.post("/login")
async def login_for_access_token(username: str = Body(..., embed=True)):
    """
    一个临时的登录接口，用于生成测试用的 JWT.
    在实际应用中，这里应该有验证用户名和密码的逻辑。
    """
    access_token_expires = timedelta(minutes=30)
    # "sub" (subject) 是 JWT 中表示用户的标准字段
    access_token = create_access_token(
        data={"sub": username, "roles": ["user"]},  # 我们可以顺便加上角色信息
        expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}


@router.get("/")
def read_root():
    return {"message": "AI 网关已启动。"}


@router.get("/health")
def health_check():
    return {"status": "ok"}


# --- 更新: 受保护的核心查询端点 ---
@router.post("/v1/query")
async def process_ai_query(request: Request, request_body: AIQueryRequest):
    """
    接收并处理 AI 查询请求 (此接口现在受 token 保护)。
    """
    # 从 request.state 中获取由中间件附加的用户信息
    current_user = request.state.user
    username = current_user.get("sub")

    print(f"Authenticated user '{username}' is making a query: '{request_body.query}'")

    return {
        "status": "success",
        "user": username,
        "received_query": request_body.query,
        "mock_response": "这是一个来自AI网关的、经过认证的模拟回答。"
    }