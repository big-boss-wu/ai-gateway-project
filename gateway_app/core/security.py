# gateway_app/core/security.py
from datetime import datetime, timedelta, timezone
from fastapi import HTTPException, status
import jwt
from gateway_app.core.config import settings


def create_access_token(data: dict, expires_delta: timedelta | None = None):
    """
    创建一个 JWT access token.
    :param data: 需要编码到 token 中的数据 (payload).
    :param expires_delta: token 的可选过期时间.
    """
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        # 默认设置为15分钟过期
        expire = datetime.now(timezone.utc) + timedelta(minutes=15)

    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)
    return encoded_jwt


def verify_token(token: str):
    """
    验证 JWT token.
    如果验证成功，返回 token 的 payload.
    如果验证失败，抛出 HTTPException.
    """
    try:
        payload = jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        # Token 已过期
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token has expired",
            headers={"WWW-Authenticate": "Bearer"},
        )
    except jwt.InvalidTokenError:
        # Token 无效 (格式错误、签名不对等)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )