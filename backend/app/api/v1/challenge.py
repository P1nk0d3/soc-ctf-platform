from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Request, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.dependencies import get_current_active_user, get_current_admin_user
from app.models.user import User
from app.schemas.challenge import (
    CategoryCreate, CategoryUpdate, CategoryResponse,
    ChallengeCreate, ChallengeUpdate, ChallengePublicResponse, ChallengeAdminResponse,
    SubmissionCreate, SubmissionResponse
)
from app.crud.challenge import crud_category, crud_challenge, crud_submission
from app.models.challenge import Challenge, Category
from app.schemas.user import UserRankResponse
from slowapi import Limiter
from app.core.limiter import limiter

router = APIRouter()


# ==========================================
# 公开接口：所有用户可访问
# ==========================================

# 获取所有分类
@router.get("/categories", response_model=List[CategoryResponse], tags=["题目分类"])
async def get_all_categories(
        db: AsyncSession = Depends(get_db)
):
    """获取所有启用的题目分类"""
    return await crud_category.get_all(db, only_active=True)


# 获取题目列表
@router.get("/challenges", response_model=List[ChallengePublicResponse], tags=["题目管理"])
async def get_challenges(
        category_id: Optional[int] = None,
        difficulty: Optional[str] = None,
        db: AsyncSession = Depends(get_db),
        current_user: User = Depends(get_current_active_user)
):
    """获取已发布的题目列表（需登录）"""
    challenges = await crud_challenge.get_all(
        db,
        category_id=category_id,
        difficulty=difficulty,
        only_active=True
    )

    # 标记用户是否已经解出该题
    result = []
    for challenge in challenges:
        is_solved = await crud_submission.check_user_solved(db, user_id=current_user.id, challenge_id=challenge.id)
        challenge_data = ChallengePublicResponse.model_validate(challenge)
        challenge_data.is_solved = is_solved
        result.append(challenge_data)

    return result


# 获取题目详情
@router.get("/challenges/{challenge_id}", response_model=ChallengePublicResponse, tags=["题目管理"])
async def get_challenge_detail(
        challenge_id: int,
        db: AsyncSession = Depends(get_db),
        current_user: User = Depends(get_current_active_user)
):
    """获取题目详情（需登录）"""
    challenge = await crud_challenge.get(db, id=challenge_id)
    if not challenge:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="题目不存在"
        )
    if not challenge.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="题目未发布"
        )

    # 增加查看次数
    await crud_challenge.increase_view_count(db, id=challenge_id)
    # 标记是否解出
    is_solved = await crud_submission.check_user_solved(db, user_id=current_user.id, challenge_id=challenge_id)

    challenge_data = ChallengePublicResponse.model_validate(challenge)
    challenge_data.is_solved = is_solved
    return challenge_data


# 提交Flag
@limiter.limit("1/6seconds")
@router.post("/challenges/submit", response_model=SubmissionResponse, tags=["题目管理"])
async def submit_flag(
        request: Request,
        submission_in: SubmissionCreate,
        db: AsyncSession = Depends(get_db),
        current_user: User = Depends(get_current_active_user)
):
    """提交Flag答题"""
    # 1. 检查题目是否存在
    challenge = await crud_challenge.get(db, id=submission_in.challenge_id)
    if not challenge or not challenge.is_active:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="题目不存在"
        )

    # 2. 检查是否已经解出
    already_solved = await crud_submission.check_user_solved(db, user_id=current_user.id, challenge_id=challenge.id)
    if already_solved:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="你已经解出这道题了，无需重复提交"
        )

    # 3. 检查Flag是否正确
    is_correct = (submission_in.flag.strip() == challenge.flag.strip())

    # 4. 保存提交记录
    submission = await crud_submission.create(
        db,
        user_id=current_user.id,
        obj_in=submission_in,
        ip_address=request.client.host
    )

    # 5. 如果正确，更新解出人数和用户积分
    if is_correct:
        await crud_challenge.increase_solve_count(db, id=challenge.id)
        # 更新用户积分、解题数 和 最后解题时间
        from sqlalchemy import update
        from app.models.user import User
        from datetime import datetime
        await db.execute(
            update(User).where(User.id == current_user.id).values(
                total_point=User.total_point + challenge.point,
                solved_count=User.solved_count + 1,
                last_solve_time=datetime.utcnow()  # 新增这一行
            )
        )
        await db.commit()

    # 6. 更新提交结果并返回
    submission.is_correct = is_correct
    await db.commit()
    await db.refresh(submission)

    return submission


# 获取我的提交记录
@router.get("/submissions/my", response_model=List[SubmissionResponse], tags=["提交记录"])
async def get_my_submissions(
        db: AsyncSession = Depends(get_db),
        current_user: User = Depends(get_current_active_user)
):
    """获取当前用户的提交记录"""
    submissions = await crud_submission.get_user_submissions(db, user_id=current_user.id)
    return submissions


# ==========================================
# 管理员接口：仅管理员可访问
# ==========================================

# 分类管理
@router.post("/admin/categories", response_model=CategoryResponse, tags=["管理员-分类管理"])
async def create_category(
        category_in: CategoryCreate,
        db: AsyncSession = Depends(get_db),
        _: User = Depends(get_current_admin_user)
):
    """创建题目分类"""
    existing = await crud_category.get_by_name(db, name=category_in.name)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="分类名称已存在"
        )
    return await crud_category.create(db, obj_in=category_in)


@router.put("/admin/categories/{category_id}", response_model=CategoryResponse, tags=["管理员-分类管理"])
async def update_category(
        category_id: int,
        category_in: CategoryUpdate,
        db: AsyncSession = Depends(get_db),
        _: User = Depends(get_current_admin_user)
):
    """更新题目分类"""
    category = await crud_category.get(db, id=category_id)
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="分类不存在"
        )
    return await crud_category.update(db, db_obj=category, obj_in=category_in)


@router.delete("/admin/categories/{category_id}", tags=["管理员-分类管理"])
async def delete_category(
        category_id: int,
        db: AsyncSession = Depends(get_db),
        _: User = Depends(get_current_admin_user)
):
    """删除题目分类"""
    success = await crud_category.remove(db, id=category_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="分类不存在"
        )
    return {"message": "删除成功"}


# 题目管理
@router.get("/admin/challenges", response_model=List[ChallengeAdminResponse], tags=["管理员-题目管理"])
async def admin_get_all_challenges(
        db: AsyncSession = Depends(get_db),
        _: User = Depends(get_current_admin_user)
):
    """管理员获取所有题目（包含未发布）"""
    return await crud_challenge.get_all(db, only_active=False)


@router.post("/admin/challenges", response_model=ChallengeAdminResponse, tags=["管理员-题目管理"])
async def create_challenge(
        challenge_in: ChallengeCreate,
        db: AsyncSession = Depends(get_db),
        _: User = Depends(get_current_admin_user)
):
    """创建题目"""
    # 1. 检查分类是否存在
    category = await crud_category.get(db, id=challenge_in.category_id)
    if not category:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="所属分类不存在"
        )

    # 2. 创建题目 (不使用 crud_challenge.create，直接写)
    db_obj = Challenge(**challenge_in.model_dump())
    db.add(db_obj)
    await db.commit()
    await db.refresh(db_obj)

    # 3. 【关键】手动构建返回数据，完全避开 ORM 关系
    # 我们把 Challenge 对象转成字典，然后手动把 category 塞进去
    result = ChallengeAdminResponse.model_validate(db_obj)
    result.category = CategoryResponse.model_validate(category)

    return result


@router.put("/admin/challenges/{challenge_id}", response_model=ChallengeAdminResponse, tags=["管理员-题目管理"])
async def update_challenge(
        challenge_id: int,
        challenge_in: ChallengeUpdate,
        db: AsyncSession = Depends(get_db),
        _: User = Depends(get_current_admin_user)
):
    """更新题目"""
    challenge = await crud_challenge.get(db, id=challenge_id)
    if not challenge:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="题目不存在"
        )

    # 如果更新了分类，检查分类是否存在
    category = None
    if challenge_in.category_id:
        category = await crud_category.get(db, id=challenge_in.category_id)
        if not category:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="所属分类不存在"
            )

    # 更新题目
    updated_challenge = await crud_challenge.update(db, db_obj=challenge, obj_in=challenge_in)

    # 手动构建返回数据
    result = ChallengeAdminResponse.model_validate(updated_challenge)

    # 如果没改分类，我们需要手动查一下旧分类
    if not category:
        category = await crud_category.get(db, id=updated_challenge.category_id)

    result.category = CategoryResponse.model_validate(category)
    return result


@router.delete("/admin/challenges/{challenge_id}", tags=["管理员-题目管理"])
async def delete_challenge(
        challenge_id: int,
        db: AsyncSession = Depends(get_db),
        _: User = Depends(get_current_admin_user)
):
    """删除题目"""
    success = await crud_challenge.remove(db, id=challenge_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="题目不存在"
        )
    return {"message": "删除成功"}


# ==========================================
# 排行榜接口
# ==========================================

# 排行榜接口（最终版）
@router.get("/leaderboard", response_model=List[UserRankResponse], tags=["排行榜"])
async def get_leaderboard(
    limit: int = Query(100, ge=1, le=200, description="返回人数限制"),
    db: AsyncSession = Depends(get_db)
):
    """获取CTF排行榜（公开接口）"""
    from app.crud.user import get_rankings
    users = await get_rankings(db, limit=limit)
    return users