from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from app.models.challenge import ChallengeDifficulty, ChallengeType

# ====================== 分类相关 ======================
class CategoryBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=50, description="分类名称")
    description: Optional[str] = Field(None, max_length=255, description="分类描述")
    sort_order: Optional[int] = Field(0, description="排序权重")
    is_active: Optional[bool] = Field(True, description="是否启用")

class CategoryCreate(CategoryBase):
    pass

class CategoryUpdate(CategoryBase):
    name: Optional[str] = Field(None, min_length=1, max_length=50)

class CategoryResponse(CategoryBase):
    id: int
    create_time: datetime

    class Config:
        from_attributes = True

# ====================== 题目相关 ======================
class ChallengeBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=100, description="题目标题")
    description: str = Field(..., description="题目描述")
    category_id: int = Field(..., description="所属分类ID")
    type: ChallengeType = Field(..., description="题目类型")
    difficulty: ChallengeDifficulty = Field(..., description="题目难度")
    point: int = Field(100, ge=1, description="题目分值")
    hint: Optional[str] = Field(None, description="题目提示")
    attachment_url: Optional[str] = Field(None, description="附件地址")
    is_active: Optional[bool] = Field(False, description="是否发布")

class ChallengeCreate(ChallengeBase):
    flag: str = Field(..., min_length=1, max_length=255, description="题目Flag")

class ChallengeUpdate(ChallengeBase):
    title: Optional[str] = Field(None, min_length=1, max_length=100)
    category_id: Optional[int] = None
    flag: Optional[str] = Field(None, min_length=1, max_length=255)

# 给普通用户看的题目信息（隐藏Flag）
class ChallengePublicResponse(BaseModel):
    id: int
    title: str
    description: str
    category: CategoryResponse
    type: ChallengeType
    difficulty: ChallengeDifficulty
    point: int
    hint: Optional[str]
    attachment_url: Optional[str]
    solve_count: int
    view_count: int
    is_solved: Optional[bool] = None # 标记当前用户是否解出

    class Config:
        from_attributes = True

# 在 ChallengeAdminResponse 类中
class ChallengeAdminResponse(ChallengeBase):
    id: int
    flag: str
    solve_count: int
    view_count: int
    create_time: datetime
    update_time: datetime
    # 把 category 改成 Optional，或者干脆先注释掉，我们手动加
    category: Optional[CategoryResponse] = None

    class Config:
        from_attributes = True
# ====================== 提交记录相关 ======================
class SubmissionCreate(BaseModel):
    challenge_id: int = Field(..., description="题目ID")
    flag: str = Field(..., min_length=1, max_length=255, description="提交的Flag")

class SubmissionResponse(BaseModel):
    id: int
    challenge_id: int
    challenge_title: Optional[str] = None
    is_correct: bool
    submit_time: datetime

    class Config:
        from_attributes = True