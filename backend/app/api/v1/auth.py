from datetime import timedelta
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import update

from app.core.database import get_db
from app.core.config import settings
from app.core.security import (
    create_access_token,
    get_current_active_user,
    verify_password
)
from app.schemas.user import (
    UserCreate, UserResponse, Token, Message
)
from app.crud.user import crud_user
from app.models.user import User

router = APIRouter()


# ==========================================
# 1. 用户注册
# ==========================================
@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(*, db: AsyncSession = Depends(get_db), user_in: UserCreate):
    """
    注册新用户
    """
    # 检查用户名是否已存在
    user = await crud_user.get_by_username(db, username=user_in.username)
    if user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="用户名已被注册"
        )

    # 检查邮箱是否已存在
    user = await crud_user.get_by_email(db, email=user_in.email)
    if user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="邮箱已被注册"
        )

    # 创建用户
    user = await crud_user.create(db, obj_in=user_in)
    return user


# ==========================================
# 2. 用户登录 (兼容 OAuth2 表单)
# ==========================================
@router.post("/login", response_model=Token)
async def login(
        *,
        db: AsyncSession = Depends(get_db),
        form_data: OAuth2PasswordRequestForm = Depends()
):
    """
    登录获取Token (OAuth2 标准格式)
    - username: 可以是用户名或邮箱
    - password: 密码
    """
    # 1. 验证用户
    user = await crud_user.authenticate(
        db,
        username_or_email=form_data.username,
        password=form_data.password
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名/邮箱或密码错误",
            headers={"WWW-Authenticate": "Bearer"},
        )
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="用户已被禁用"
        )

    # 2. 更新最后登录时间
    from datetime import datetime
    await db.execute(
        update(User).where(User.id == user.id).values(last_login_time=datetime.utcnow())
    )
    await db.commit()

    # 3. 创建 Token
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": str(user.id)}, expires_delta=access_token_expires
    )

    return Token(
        access_token=access_token,
        token_type="bearer",
        user_info=UserResponse.model_validate(user)
    )


# ==========================================
# 3. 获取当前用户信息 (测试用)
# ==========================================
@router.get("/me", response_model=UserResponse)
async def get_me(current_user: User = Depends(get_current_active_user)):
    """
    获取当前登录用户的信息
    """
    return current_user