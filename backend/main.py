from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.core.config import settings
from app.api.v1 import auth, challenge  # 新增challenge
# 新增限流导入
from slowapi import _rate_limit_exceeded_handler
from app.core.limiter import limiter, RateLimitExceeded

# 初始化app
app = FastAPI(...)

# 注册限流器 + 限流异常处理
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# 自定义限流返回提示（更友好）
@app.exception_handler(RateLimitExceeded)
async def rate_limit_exceeded_handler(request: Request, exc: RateLimitExceeded):
    return JSONResponse(
        status_code=429,
        content={
            "code": 429,
            "msg": "提交过于频繁！请 6 秒后再尝试提交 Flag",
            "detail": str(exc)
        }
    )

# 创建FastAPI应用
app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"/api/v1/openapi.json",
    docs_url="/docs",
    redoc_url="/redoc"
)

# 全局异常处理：开发环境用，返回详细错误信息
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    import traceback
    # 把错误打印到终端
    traceback.print_exc()
    # 把详细错误返回给前端
    return JSONResponse(
        status_code=500,
        content={
            "code": 500,
            "msg": "服务器内部错误",
            "error_detail": str(exc),
            "traceback": traceback.format_exc()
        }
    )

# 配置CORS跨域
if settings.BACKEND_CORS_ORIGINS:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[str(origin) for origin in settings.BACKEND_CORS_ORIGINS],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

# 挂载路由
app.include_router(auth.router, prefix="/api/v1/auth", tags=["认证"])
app.include_router(challenge.router, prefix="/api/v1", tags=["题目系统"])

# 测试接口
@app.get("/", tags=["Root"])
async def root():
    return {"message": "Welcome to SOC CTF Platform!", "status": "ok"}

@app.get("/api/health", tags=["Health"])
async def health_check():
    return {"status": "healthy"}