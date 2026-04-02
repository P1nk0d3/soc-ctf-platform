from typing import Optional, List
from sqlalchemy import select, or_
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate


class CRUDUser:
    def __init__(self, model):
        self.model = model

    async def get(self, db: AsyncSession, id: int) -> Optional[User]:
        result = await db.execute(select(self.model).where(self.model.id == id))
        return result.scalar_one_or_none()

    async def get_by_username(self, db: AsyncSession, username: str) -> Optional[User]:
        result = await db.execute(select(self.model).where(self.model.username == username))
        return result.scalar_one_or_none()

    async def get_by_email(self, db: AsyncSession, email: str) -> Optional[User]:
        result = await db.execute(select(self.model).where(self.model.email == email))
        return result.scalar_one_or_none()

    async def get_by_username_or_email(self, db: AsyncSession, username_or_email: str) -> Optional[User]:
        result = await db.execute(
            select(self.model).where(
                or_(
                    self.model.username == username_or_email,
                    self.model.email == username_or_email
                )
            )
        )
        return result.scalar_one_or_none()

    async def create(self, db: AsyncSession, obj_in: UserCreate) -> User:
        # 注意看这里：导入是在函数里面的！
        from app.core.security import get_password_hash

        hashed_password = get_password_hash(obj_in.password)
        db_obj = User(
            username=obj_in.username,
            email=obj_in.email,
            hashed_password=hashed_password,
            nickname=obj_in.username,
            role="user"
        )
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def authenticate(self, db: AsyncSession, username_or_email: str, password: str) -> Optional[User]:
        # 注意看这里：导入是在函数里面的！
        from app.core.security import verify_password

        user = await self.get_by_username_or_email(db, username_or_email=username_or_email)
        if not user:
            return None
        if not verify_password(password, user.hashed_password):
            return None
        return user

    # 获取排行榜（按积分→解题数排序）
    async def get_rankings(db: AsyncSession, limit: int = 100) -> List[User]:
        result = await db.execute(
            select(User)
            .where(User.is_active == True)
            .order_by(
                User.total_point.desc(),
                User.solved_count.desc()
            )
            .limit(limit)
        )
        return result.scalars().all()


crud_user = CRUDUser(User)