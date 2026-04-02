from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base


class User(Base):
    __tablename__ = "users"

    # 基础字段
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    username = Column(String(50), unique=True, index=True, nullable=False, comment="用户名")
    email = Column(String(100), unique=True, index=True, nullable=False, comment="邮箱")
    hashed_password = Column(String(255), nullable=False, comment="哈希后的密码")

    # 个人信息
    nickname = Column(String(50), nullable=True, comment="昵称")
    avatar = Column(String(255), nullable=True, comment="头像地址")

    # 权限与状态
    role = Column(String(20), default="user", nullable=False, comment="角色：user/admin")
    is_active = Column(Boolean, default=True, nullable=False, comment="是否激活")

    # CTF相关字段（提前预留）
    total_point = Column(Integer, default=0, nullable=False, comment="总积分")
    solved_count = Column(Integer, default=0, nullable=False, comment="已完成题目数")

    # 时间字段
    create_time = Column(DateTime(timezone=True), server_default=func.now(), comment="创建时间")
    update_time = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), comment="更新时间")
    last_login_time = Column(DateTime(timezone=True), nullable=True, comment="最后登录时间")

    # 关联提交记录
    submissions = relationship("Submission", back_populates="user")

    last_solve_time = Column(DateTime(timezone=True), nullable=True, comment="最后解题时间")