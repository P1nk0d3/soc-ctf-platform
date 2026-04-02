from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from fastapi import Request

# 自定义：通过用户ID限流（未登录则用IP）
def get_user_id_or_ip(request: Request):
    try:
        # 从请求中获取当前登录用户ID
        user_id = request.state.user.id
        return f"user:{user_id}"
    except:
        # 未登录用户用IP限流
        return get_remote_address(request)

# 初始化限流器（存储使用redis）
limiter = Limiter(
    key_func=get_user_id_or_ip,
    storage_uri="redis://localhost:6379/0",  # 项目默认redis地址
    strategy="fixed-window"
)