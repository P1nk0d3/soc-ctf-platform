from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Text, Enum, UniqueConstraint
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base
import enum

# 题目难度枚举
class ChallengeDifficulty(str, enum.Enum):
    EASY = "easy"       # 简单
    MEDIUM = "medium"   # 中等
    HARD = "hard"       # 困难
    EXTREME = "extreme" # 极限

# 题目类型枚举（可根据你的需求扩展）
class ChallengeType(str, enum.Enum):
    WEB = "web"
    PWN = "pwn"
    CRYPTO = "crypto"
    REVERSE = "reverse"
    MISC = "misc"
    FORENSICS = "forensics"
    STEGANO = "stegano"

# ====================== 1. 题目分类表 ======================
class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(50), unique=True, nullable=False, comment="分类名称")
    description = Column(String(255), nullable=True, comment="分类描述")
    sort_order = Column(Integer, default=0, comment="排序权重")
    is_active = Column(Boolean, default=True, comment="是否启用")
    create_time = Column(DateTime(timezone=True), server_default=func.now(), comment="创建时间")

    # 关联题目
    challenges = relationship("Challenge", back_populates="category")

# ====================== 2. 题目表 ======================
class Challenge(Base):
    __tablename__ = "challenges"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(100), nullable=False, comment="题目标题")
    description = Column(Text, nullable=False, comment="题目描述")
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False, comment="所属分类ID")
    type = Column(Enum(ChallengeType), nullable=False, comment="题目类型")
    difficulty = Column(Enum(ChallengeDifficulty), nullable=False, comment="题目难度")
    flag = Column(String(255), nullable=False, comment="题目Flag")
    point = Column(Integer, default=100, nullable=False, comment="题目分值")
    hint = Column(Text, nullable=True, comment="题目提示")
    attachment_url = Column(String(255), nullable=True, comment="附件下载地址")
    is_active = Column(Boolean, default=False, comment="是否启用（发布）")
    solve_count = Column(Integer, default=0, nullable=False, comment="解出人数")
    view_count = Column(Integer, default=0, nullable=False, comment="查看次数")
    create_time = Column(DateTime(timezone=True), server_default=func.now(), comment="创建时间")
    update_time = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), comment="更新时间")

    # 关联
    category = relationship("Category", back_populates="challenges")
    submissions = relationship("Submission", back_populates="challenge")

# ====================== 3. 答题提交记录表 ======================
class Submission(Base):
    __tablename__ = "submissions"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, comment="提交用户ID")
    challenge_id = Column(Integer, ForeignKey("challenges.id"), nullable=False, comment="题目ID")
    flag = Column(String(255), nullable=False, comment="提交的Flag")
    is_correct = Column(Boolean, default=False, comment="是否正确")
    submit_time = Column(DateTime(timezone=True), server_default=func.now(), comment="提交时间")
    ip_address = Column(String(50), nullable=True, comment="提交IP地址")

    # 关联
    user = relationship("User")
    challenge = relationship("Challenge", back_populates="submissions")

    # 联合唯一索引：一个用户对一个题目只能有一次正确提交
    __table_args__ = (
        UniqueConstraint('user_id', 'challenge_id', 'is_correct', name='unique_user_challenge_correct'),
    )