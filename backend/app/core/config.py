from typing import List
from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache
import os

# ================= 关键：获取 .env 文件的绝对路径 =================
# 获取当前文件 (config.py) 的所在目录
current_dir = os.path.dirname(os.path.abspath(__file__))
# 往上两级，找到 backend 目录 (config.py -> app -> backend)
backend_dir = os.path.dirname(os.path.dirname(current_dir))
# 拼接出 .env 的绝对路径
env_file_path = os.path.join(backend_dir, ".env")


# ===================================================================

class Settings(BaseSettings):
    PROJECT_NAME: str = "SOC CTF Platform"
    DEBUG: bool = True

    # 数据库
    DATABASE_URL: str

    # Redis
    REDIS_URL: str

    # JWT
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # CORS
    BACKEND_CORS_ORIGINS: List[str] = ["http://localhost:5173", "http://localhost:3000"]

    # 这里显式指定 env_file
    model_config = SettingsConfigDict(
        env_file=env_file_path,
        case_sensitive=True,
        extra='ignore'
    )


@lru_cache()
def get_settings():
    return Settings()


settings = get_settings()