from app.core.security import get_current_user, get_current_active_user
from fastapi import Depends, HTTPException, status
from app.models.user import User

# 之前的导入保留，新增下面的代码

async def get_current_admin_user(
    current_user: User = Depends(get_current_active_user)
):
    """获取当前管理员用户，非管理员直接抛出403"""
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="权限不足，仅管理员可操作"
        )
    return current_user