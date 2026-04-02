from typing import Optional, List
from sqlalchemy import select, update, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.challenge import Category, Challenge, Submission
from app.schemas.challenge import CategoryCreate, CategoryUpdate, ChallengeCreate, ChallengeUpdate

# ====================== 分类CRUD ======================
class CRUDCategory:
    def __init__(self, model):
        self.model = model

    async def get(self, db: AsyncSession, id: int) -> Optional[Category]:
        result = await db.execute(select(self.model).where(self.model.id == id))
        return result.scalar_one_or_none()

    async def get_by_name(self, db: AsyncSession, name: str) -> Optional[Category]:
        result = await db.execute(select(self.model).where(self.model.name == name))
        return result.scalar_one_or_none()

    async def get_all(self, db: AsyncSession, only_active: bool = True) -> List[Category]:
        query = select(self.model).order_by(self.model.sort_order)
        if only_active:
            query = query.where(self.model.is_active == True)
        result = await db.execute(query)
        return result.scalars().all()

    # 在 CRUDChallenge 类中
    async def create(self, db: AsyncSession, obj_in: ChallengeCreate) -> Challenge:
        db_obj = Challenge(**obj_in.model_dump())
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)

        # 【关键修改】手动预加载 category 关联对象
        # 因为是异步环境，我们需要显式地再查一次，把 category 带出来
        result = await db.execute(
            select(self.model)
            .where(self.model.id == db_obj.id)
            .options(selectinload(self.model.category))
        )
        return result.scalar_one()

    async def update(self, db: AsyncSession, db_obj: Category, obj_in: CategoryUpdate) -> Category:
        update_data = obj_in.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_obj, field, value)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def remove(self, db: AsyncSession, id: int) -> bool:
        result = await db.execute(select(self.model).where(self.model.id == id))
        obj = result.scalar_one_or_none()
        if obj:
            await db.delete(obj)
            await db.commit()
            return True
        return False

# ====================== 题目CRUD ======================
class CRUDChallenge:
    def __init__(self, model):
        self.model = model

    async def get(self, db: AsyncSession, id: int, with_category: bool = True) -> Optional[Challenge]:
        query = select(self.model).where(self.model.id == id)
        if with_category:
            query = query.options(selectinload(self.model.category))
        result = await db.execute(query)
        return result.scalar_one_or_none()

    async def get_all(
        self,
        db: AsyncSession,
        category_id: Optional[int] = None,
        difficulty: Optional[str] = None,
        only_active: bool = True,
        with_category: bool = True
    ) -> List[Challenge]:
        query = select(self.model)
        if with_category:
            query = query.options(selectinload(self.model.category))
        if category_id:
            query = query.where(self.model.category_id == category_id)
        if difficulty:
            query = query.where(self.model.difficulty == difficulty)
        if only_active:
            query = query.where(self.model.is_active == True)
        query = query.order_by(self.model.point, self.model.id)
        result = await db.execute(query)
        return result.scalars().all()

    async def create(self, db: AsyncSession, obj_in: ChallengeCreate) -> Challenge:
        db_obj = Challenge(**obj_in.model_dump())
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def update(self, db: AsyncSession, db_obj: Challenge, obj_in: ChallengeUpdate) -> Challenge:
        update_data = obj_in.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_obj, field, value)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def remove(self, db: AsyncSession, id: int) -> bool:
        result = await db.execute(select(self.model).where(self.model.id == id))
        obj = result.scalar_one_or_none()
        if obj:
            await db.delete(obj)
            await db.commit()
            return True
        return False

    async def increase_view_count(self, db: AsyncSession, id: int):
        """增加题目查看次数"""
        await db.execute(
            update(self.model).where(self.model.id == id).values(view_count = self.model.view_count + 1)
        )
        await db.commit()

    async def increase_solve_count(self, db: AsyncSession, id: int):
        """增加题目解出人数"""
        await db.execute(
            update(self.model).where(self.model.id == id).values(solve_count = self.model.solve_count + 1)
        )
        await db.commit()

# ====================== 提交记录CRUD ======================
class CRUDSubmission:
    def __init__(self, model):
        self.model = model

    async def check_user_solved(self, db: AsyncSession, user_id: int, challenge_id: int) -> bool:
        """检查用户是否已经解出该题"""
        result = await db.execute(
            select(self.model).where(
                self.model.user_id == user_id,
                self.model.challenge_id == challenge_id,
                self.model.is_correct == True
            )
        )
        return result.scalar_one_or_none() is not None

    async def create(self, db: AsyncSession, user_id: int, obj_in: ChallengeCreate, ip_address: Optional[str] = None) -> Submission:
        db_obj = Submission(
            user_id=user_id,
            challenge_id=obj_in.challenge_id,
            flag=obj_in.flag,
            ip_address=ip_address
        )
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def get_user_submissions(self, db: AsyncSession, user_id: int) -> List[Submission]:
        result = await db.execute(
            select(self.model).where(self.model.user_id == user_id).order_by(self.model.submit_time.desc())
        )
        return result.scalars().all()

# 实例化
crud_category = CRUDCategory(Category)
crud_challenge = CRUDChallenge(Challenge)
crud_submission = CRUDSubmission(Submission)