import sys
import os
from app.models.challenge import Category, Challenge, Submission

# ================= 路径魔法处理 =================
# 获取当前文件的绝对路径
file_path = os.path.abspath(__file__)
# 获取 backend 文件夹路径
backend_dir = os.path.dirname(file_path)
# 获取项目根目录 (soc-ctf-platform)
project_root = os.path.dirname(backend_dir)

# 关键：把 backend 文件夹加入 sys.path
# 这样 Python 就能直接看到 app 文件夹了
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

# ================= 下面是正常代码 =================
import asyncio
from app.core.database import engine, Base
from app.models.user import User

async def init_db():
    print("🚀 开始连接数据库...")
    try:
        async with engine.begin() as conn:
            print("📝 正在创建数据表...")
            # 创建所有表
            await conn.run_sync(Base.metadata.create_all)
        print("✅ 数据库表创建成功！")
    except Exception as e:
        print(f"❌ 出错了: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(init_db())