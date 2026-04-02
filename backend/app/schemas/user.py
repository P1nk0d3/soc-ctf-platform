from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional
from datetime import datetime

# ==========================================
# 基础模型
# ==========================================
class UserBase(BaseModel):
    username: str = Field(..., min_length=3, max_length=50, description="用户名")
    email: EmailStr = Field(..., description="邮箱")

# ==========================================
# 请求模型 (接收前端数据)
# ==========================================
class UserCreate(UserBase):
    password: str = Field(..., min_length=6, max_length=32, description="密码")
    confirm_password: str = Field(..., description="确认密码")

    # 自定义验证器：检查两次密码是否一致
    @field_validator('confirm_password')
    def passwords_match(cls, v, info):
        if 'password' in info.data and v != info.data['password']:
            raise ValueError('两次输入的密码不一致')
        return v

class UserLogin(BaseModel):
    # 支持用用户名或邮箱登录
    username_or_email: str = Field(..., description="用户名或邮箱")
    password: str = Field(..., description="密码")

class UserUpdate(BaseModel):
    nickname: Optional[str] = Field(None, max_length=50, description="昵称")
    avatar: Optional[str] = Field(None, description="头像地址")

class UserPasswordReset(BaseModel):
    old_password: str = Field(..., description="旧密码")
    new_password: str = Field(..., min_length=6, max_length=32, description="新密码")
    confirm_new_password: str = Field(..., description="确认新密码")

    @field_validator('confirm_new_password')
    def new_passwords_match(cls, v, info):
        if 'new_password' in info.data and v != info.data['new_password']:
            raise ValueError('两次输入的新密码不一致')
        return v

# ==========================================
# 响应模型 (返回给前端数据)
# ==========================================
class UserResponse(UserBase):
    id: int
    nickname: Optional[str]
    role: str
    is_active: bool
    total_point: int
    solved_count: int
    create_time: datetime
    last_login_time: Optional[datetime]

    class Config:
        from_attributes = True  # 允许从ORM对象转换

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_info: UserResponse

class Message(BaseModel):
    message: str

# 新增：排行榜用户信息
class UserRankResponse(BaseModel):
    id: int
    username: str
    nickname: Optional[str]
    total_point: int
    solved_count: int
    last_solve_time: Optional[datetime] = None

    class Config:
        from_attributes = True