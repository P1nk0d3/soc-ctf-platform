# 个人SOC+CTF Web靶场平台 全周期开发计划
## 全局前置说明（所有AI生成代码必须严格遵循）
### 固定技术栈（全项目统一，禁止随意变更）
| 模块 | 技术选型与固定版本 |
|------|---------------------|
| 后端核心 | Python 3.11+、FastAPI 0.109.0+、Pydantic 2.0+、SQLAlchemy 2.0+ |
| 数据库 | PostgreSQL 15+（关系型数据）、Redis 7.0+（缓存、消息队列、限流） |
| 异步任务 | Celery 5.3+（容器异步管理、定时销毁） |
| 容器管理 | Docker 25+、Docker SDK for Python 7.0+ |
| 前端 | Vue 3.4+、Vite 5.0+、Element Plus 2.5+、Pinia 2.1+、Vue Router 4.3+、Axios 1.6+ |
| SOC基础设施 | Loki 2.9+（日志存储）、Promtail 2.9+（日志采集）、Suricata 7.0+（IDS入侵检测）、Grafana 10.4+（可视化） |
| 反向代理 | Nginx 1.25+ |

### 全局代码与安全规范（所有生成代码必须强制执行）
1.  后端代码严格遵循PEP8规范，全量类型注解，函数/类必须包含清晰的docstring，统一的接口返回格式，统一的HTTP错误处理
2.  所有用户输入必须经过严格的参数校验，禁止未过滤的用户输入进入数据库、Docker命令、系统调用
3.  所有涉及用户资源的接口，必须校验当前登录用户ID与资源所属用户ID一致性，管理员除外，杜绝越权漏洞
4.  密码必须使用bcrypt哈希存储，禁止明文/弱哈希；JWT鉴权必须包含过期时间、刷新机制，敏感接口必须校验权限
5.  Docker容器必须做严格安全隔离：禁止特权模式、禁用所有不必要的Linux Capabilities、只读根文件系统、独立桥接网络、禁止挂载宿主机敏感目录，防止容器逃逸
6.  前端代码遵循Vue3组合式API规范，使用`<script setup>`语法，组件化拆分，统一的请求拦截器、错误处理、Token管理
7.  所有生成代码必须包含完整的依赖导入、可直接运行、配套的测试用例、部署说明

---

## 开发总周期：10周，分7个阶段，循序渐进，每阶段完成后可直接运行验证
---

### 阶段0：项目初始化与环境搭建
**周期**：1周
**核心里程碑**：完成全栈项目骨架搭建、开发环境一键部署、基础设施容器化编排
**前置依赖**：本地/服务器已安装Docker、Docker Compose、Python 3.11+、Node.js 20+
**验收标准**：执行单条命令可启动所有基础服务，前后端项目可正常启动、数据库连接正常

#### 本阶段需开发的功能 & 对应AI代码生成提示词
---
##### 功能1：后端FastAPI项目骨架初始化
**AI生成提示词**：
```
请为我生成一个符合生产规范的FastAPI项目骨架，严格遵循以下要求：
1.  技术栈：Python 3.11+、FastAPI 0.109.0+、SQLAlchemy 2.0+、Pydantic 2.0+、asyncpg（PostgreSQL异步驱动）、aioredis、bcrypt、python-jose[cryptography]
2.  项目结构采用分层架构，必须包含以下目录：
    - app/api：接口路由，按模块分子目录（v1/users、v1/challenges等）
    - app/core：核心配置、安全工具、异常处理、日志配置、权限中间件
    - app/crud：数据库CRUD封装，每个表对应一个crud文件
    - app/models：SQLAlchemy ORM模型，所有模型继承基础Base模型
    - app/schemas：Pydantic请求/响应模型，严格区分Create、Update、Response模型
    - app/services：业务逻辑层，复杂业务逻辑封装在此
    - app/tasks：Celery异步任务定义
    - configs：环境配置文件（开发/生产环境分离）、.env模板
    - tests：测试用例目录
    - 根目录：main.py（项目入口）、requirements.txt、Dockerfile、.gitignore
3.  核心要求：
    - 全异步实现，数据库使用异步引擎，接口全为async函数
    - 全局统一响应格式：{"code": 200, "msg": "success", "data": {}}，全局异常处理器统一捕获错误并返回对应格式
    - 配置管理使用Pydantic Settings，从.env文件读取配置，支持开发/生产环境切换
    - 内置CORS中间件配置，支持前端跨域请求
    - 自动生成API文档，配置docs_url和redoc_url
    - 日志配置使用logging模块，按级别输出到控制台和文件，支持日志轮转
    - 必须包含完整的依赖导入，所有路径使用相对导入，符合Python包规范
4.  交付内容：完整的项目目录结构、每个文件的完整代码、requirements.txt、.env模板、项目启动说明
```
---
##### 功能2：前端Vue3项目骨架初始化
**AI生成提示词**：
```
请为我生成一个符合生产规范的Vue3中后台项目骨架，严格遵循以下要求：
1.  技术栈：Vue 3.4+、Vite 5.0+、Element Plus 2.5+、Pinia 2.1+、Vue Router 4.3+、Axios 1.6+、Sass
2.  项目结构必须包含以下目录：
    - src/api：接口请求封装，按模块分文件（user.js、challenge.js等）
    - src/assets：静态资源（图片、全局样式）
    - src/components：全局公共组件，按功能分子目录
    - src/router：路由配置，包含静态路由、动态权限路由、路由守卫
    - src/stores：Pinia状态管理，包含user用户状态、app全局状态
    - src/utils：工具函数（请求封装、Token管理、权限校验、日期格式化等）
    - src/views：页面组件，按模块分子目录（login、dashboard、challenges、admin、soc等）
    - 根目录：vite.config.js、package.json、.env.development、.env.production、.gitignore
3.  核心要求：
    - 全量使用Vue3组合式API + <script setup>语法，禁止使用选项式API
    - 封装完整的Axios请求拦截器：自动携带Token、统一错误处理、超时配置、响应格式统一解析
    - 封装完整的路由守卫：未登录自动跳转到登录页、权限路由校验、页面标题动态设置
    - 全局注册Element Plus，按需引入组件样式，配置全局主题色
    - 封装Token管理工具，使用localStorage存储Token，包含Token设置、获取、删除、过期判断
    - 内置登录页、404页、首页基础布局（侧边栏、顶部导航、主内容区）
    - 配置开发环境代理，解决跨域问题，配置生产环境打包优化
4.  交付内容：完整的项目目录结构、每个文件的完整代码、package.json、环境变量模板、项目启动说明
```
---
##### 功能3：基础设施Docker Compose一键编排
**AI生成提示词**：
```
请为我生成一套完整的Docker Compose编排文件，用于部署个人SOC+CTF靶场平台的基础设施，严格遵循以下要求：
1.  必须包含的服务：PostgreSQL 15、Redis 7.0、Loki 2.9、Promtail 2.9、Grafana 10.4、Suricata 7.0
2.  核心要求：
    - 所有服务使用官方镜像，固定版本号，禁止使用latest标签
    - 每个服务配置独立的volume持久化数据，防止数据丢失
    - 配置统一的自定义桥接网络 soc-ctf-network，所有服务加入该网络，服务之间可通过服务名互相访问
    - PostgreSQL配置默认数据库、用户名、密码，开启远程访问，配置健康检查
    - Redis配置密码保护，开启持久化，配置健康检查
    - Loki配置本地存储，配置合理的 retention 日志保留时间，开启API访问，配置健康检查
    - Promtail配置采集Docker容器日志、宿主机Nginx日志、Suricata告警日志，自动关联容器标签，配置对接Loki的地址
    - Grafana配置默认管理员账号密码，预配置Loki数据源，开启匿名访问（只读），配置健康检查
    - Suricata配置宿主机流量镜像，加载Web攻击检测规则集，输出eve.json告警日志，配置日志持久化
    - 所有服务配置重启策略：unless-stopped，服务崩溃自动重启
    - 敏感配置（账号密码）通过.env文件注入，禁止硬编码在compose文件中
3.  交付内容：
    - 完整的docker-compose.yml文件
    - 配套的loki-config.yml、promtail-config.yml、suricata.yaml配置文件
    - .env环境变量模板
    - 详细的启动命令、配置说明、服务访问地址说明
```
---

### 阶段1：用户认证与权限管理系统
**周期**：1周
**核心里程碑**：完成完整的用户体系、角色权限控制、登录鉴权全流程闭环
**前置依赖**：阶段0全部完成，前后端项目可正常启动，数据库服务正常运行
**验收标准**：用户可正常注册/登录，管理员与普通用户权限完全隔离，敏感接口仅管理员可访问

#### 本阶段需开发的功能 & 对应AI代码生成提示词
---
##### 功能1：用户与角色ORM模型、Pydantic模型设计
**AI生成提示词**：
```
请基于我已有的FastAPI项目骨架（SQLAlchemy 2.0+、Pydantic 2.0+），生成用户与角色相关的完整代码，严格遵循以下要求：
1.  ORM模型设计（app/models目录）：
    - 基础Base模型：包含id（主键，自增）、create_time、update_time、is_deleted（软删除）字段，所有模型继承该Base
    - Role角色表：id、name（角色名，唯一，如admin、user）、description（角色描述）、permission_code（权限编码）
    - User用户表：id、username（用户名，唯一，不可修改）、email（邮箱，唯一）、hashed_password（哈希后的密码）、nickname（昵称）、avatar（头像地址）、role_id（外键关联Role表）、is_active（是否激活）、last_login_time（最后登录时间）
    - 模型必须配置表名、索引、外键约束，开启软删除，使用SQLAlchemy异步语法
2.  Pydantic模型设计（app/schemas目录）：
    - UserCreate：用户注册模型，包含username、email、password、confirm_password，必须包含参数校验（用户名长度6-20、邮箱格式、密码长度8-32、两次密码一致）
    - UserLogin：用户登录模型，包含username/email、password，参数校验
    - UserUpdate：用户信息修改模型，包含nickname、avatar，可选字段
    - UserPasswordReset：密码重置模型，包含old_password、new_password、confirm_new_password，参数校验
    - UserResponse：用户信息响应模型，排除密码字段，关联角色信息
    - Role相关的Create、Update、Response模型
3.  CRUD封装（app/crud目录）：
    - 封装User和Role的增删改查基础方法，包含：根据用户名/邮箱查询用户、创建用户、更新用户信息、修改密码、软删除用户、角色查询与创建
    - 所有CRUD方法为异步函数，支持软删除过滤
4.  核心要求：
    - 所有模型必须包含完整的类型注解，Pydantic模型必须配置严格的参数校验
    - 密码禁止明文出现在任何响应模型中
    - 外键关联必须配置ondelete约束，防止数据不一致
    - 必须包含完整的导入语句，与已有FastAPI项目骨架完全兼容
5.  交付内容：models、schemas、crud三个目录下的完整代码文件，详细的字段说明
```
---
##### 功能2：用户注册、登录、JWT鉴权核心工具
**AI生成提示词**：
```
请基于我已有的FastAPI项目，生成用户认证相关的核心工具与接口，严格遵循以下要求：
1.  技术栈：FastAPI、python-jose[cryptography]、bcrypt、Pydantic 2.0+、Redis
2.  核心工具封装（app/core/security.py）：
    - 密码加密函数：使用bcrypt对密码进行哈希，返回哈希后的字符串
    - 密码校验函数：比对明文密码与哈希密码，返回布尔值
    - JWT令牌生成函数：生成access_token和refresh_token，access_token过期时间30分钟，refresh_token过期时间7天，payload包含user_id、role_id
    - JWT令牌校验函数：解析token，返回payload，校验token有效性、过期时间
    - 接口限流工具：基于Redis实现，支持按用户/IP限流，可配置限流次数与时间窗口
3.  权限依赖工具（app/core/dependencies.py）：
    - get_current_user：依赖项，从请求头获取Authorization令牌，校验token有效性，返回当前登录用户对象，token无效抛出401异常
    - get_current_active_user：依赖项，校验用户是否激活，未激活抛出403异常
    - require_admin：依赖项，校验用户是否为管理员角色，非管理员抛出403异常
4.  认证接口（app/api/v1/auth.py）：
    - 注册接口：POST /api/v1/auth/register，接收UserCreate模型，校验用户名/邮箱是否已存在，加密密码后创建用户，默认分配普通用户角色，返回用户信息（不含密码）
    - 登录接口：POST /api/v1/auth/login，接收UserLogin模型，校验用户名/密码，校验用户是否激活，生成双token返回，配置Redis限流（同一IP每分钟最多5次请求，防暴力破解）
    - 刷新Token接口：POST /api/v1/auth/refresh，接收refresh_token，校验有效性后生成新的access_token返回
    - 登出接口：POST /api/v1/auth/logout，将当前token加入Redis黑名单，禁止再次使用
5.  核心要求：
    - 所有接口为异步函数，统一响应格式，统一异常处理
    - 所有用户输入必须经过严格校验，禁止SQL注入风险
    - JWT密钥、过期时间从环境配置文件读取，禁止硬编码
    - 必须处理所有异常情况，返回对应的错误码与提示信息
    - 与已有项目的ORM、Schemas完全兼容
6.  交付内容：security.py、dependencies.py、auth.py完整代码，接口测试用例，配置项说明
```
---
##### 功能3：用户信息管理接口
**AI生成提示词**：
```
请基于我已有的FastAPI项目，生成用户信息管理相关的接口，严格遵循以下要求：
1.  技术栈：FastAPI、SQLAlchemy 2.0+、Pydantic 2.0+
2.  接口要求（app/api/v1/users.py）：
    - 获取个人信息接口：GET /api/v1/users/me，依赖get_current_active_user，返回当前登录用户的完整信息（不含密码）
    - 修改个人信息接口：PUT /api/v1/users/me，依赖get_current_active_user，接收UserUpdate模型，更新用户昵称、头像，返回更新后的用户信息
    - 重置个人密码接口：PUT /api/v1/users/me/password，依赖get_current_active_user，接收UserPasswordReset模型，校验旧密码正确性，更新为新密码，返回成功提示
    - 管理员获取用户列表接口：GET /api/v1/users，依赖require_admin，支持分页、按用户名/邮箱模糊搜索、按角色筛选，返回用户列表与总数
    - 管理员修改用户角色接口：PUT /api/v1/users/{user_id}/role，依赖require_admin，修改指定用户的角色，返回更新后的用户信息
    - 管理员禁用/启用用户接口：PUT /api/v1/users/{user_id}/status，依赖require_admin，修改用户的is_active状态，返回成功提示
3.  核心要求：
    - 所有接口为异步函数，统一响应格式，统一异常处理
    - 严格权限校验：普通用户只能操作自己的信息，管理员可操作所有用户信息，杜绝越权漏洞
    - 分页参数必须校验，防止非法参数导致数据库性能问题
    - 密码重置必须严格校验旧密码，禁止越权修改他人密码
    - 所有操作必须记录日志，包含操作人、操作时间、操作内容
    - 与已有项目的ORM、Schemas、依赖项完全兼容
4.  交付内容：users.py完整代码，接口测试用例，权限说明
```
---
##### 功能4：前端登录、注册、个人中心页面开发
**AI生成提示词**：
```
请基于我已有的Vue3项目骨架，生成用户认证相关的前端页面与逻辑，严格遵循以下要求：
1.  技术栈：Vue3 + <script setup>、Element Plus、Pinia、Vue Router、Axios
2.  需开发的内容：
    - Pinia用户状态管理（stores/user.js）：封装登录、注册、刷新Token、登出、获取用户信息的方法，存储用户信息、Token、角色信息，持久化到localStorage
    - 登录页面（views/login/index.vue）：包含用户名/邮箱、密码输入框，记住密码选项，登录按钮，注册跳转链接，表单校验（必填项、格式校验），登录成功后跳转到首页，错误信息提示
    - 注册页面（views/register/index.vue）：包含用户名、邮箱、密码、确认密码输入框，注册按钮，登录跳转链接，表单校验（必填项、格式校验、两次密码一致），注册成功后跳转到登录页
    - 个人中心页面（views/user/center.vue）：展示用户个人信息，包含昵称修改、头像上传、密码重置功能，表单校验，修改成功提示
    - 路由配置：配置登录、注册、个人中心的路由，添加路由守卫，未登录用户禁止访问个人中心，已登录用户禁止访问登录/注册页
    - 全局请求拦截器适配：自动携带Token，401错误自动跳转到登录页，403错误提示权限不足
3.  核心要求：
    - 所有页面使用Element Plus组件，样式美观，适配PC端，响应式布局
    - 表单校验必须完整，所有输入项都有对应的校验规则
    - 所有异步操作都有loading状态，防止重复提交
    - 错误信息必须友好提示，使用Element Plus的Message/MessageBox组件
    - 代码组件化拆分，逻辑清晰，注释完整
    - 与后端接口完全适配，请求参数、响应格式完全匹配
4.  交付内容：user.js、登录页、注册页、个人中心页的完整代码，路由配置修改说明
```
---

### 阶段2：CTF靶场核心容器管理模块
**周期**：2周
**核心里程碑**：完成题目管理、用户容器一键启停、自动销毁、资源隔离全流程，用户可正常启动题目环境
**前置依赖**：阶段1全部完成，用户权限系统正常运行，Docker服务正常
**验收标准**：管理员可上传题目配置，用户可一键启动题目容器，获得访问地址，容器到期自动销毁，无容器逃逸风险

#### 本阶段需开发的功能 & 对应AI代码生成提示词
---
##### 功能1：题目与容器实例ORM模型、Pydantic模型设计
**AI生成提示词**：
```
请基于我已有的FastAPI项目，生成CTF题目与容器实例相关的完整代码，严格遵循以下要求：
1.  技术栈：SQLAlchemy 2.0+、Pydantic 2.0+
2.  ORM模型设计（app/models目录）：
    - 所有模型继承已有的Base基础模型（包含id、create_time、update_time、is_deleted软删除字段）
    - Challenge题目表：
        字段：id、title（题目标题，唯一）、description（题目描述，支持Markdown）、difficulty（难度：easy/medium/hard/expert）、category（分类：web）、point（积分）、flag（静态Flag模板，支持动态Flag占位符）、docker_image（Docker镜像地址）、docker_port（容器内暴露的端口）、cpu_limit（CPU限制，核心数）、memory_limit（内存限制，单位MB）、duration（容器默认运行时长，单位分钟，默认60）、is_active（是否启用）、author（题目作者）、hint（题目提示）
        约束：配置索引，title唯一，is_active过滤禁用题目
    - ContainerInstance容器实例表：
        字段：id、user_id（外键关联User表，级联删除）、challenge_id（外键关联Challenge表，级联删除）、container_id（Docker容器ID，唯一）、container_name（Docker容器名称）、host_port（宿主机映射的随机端口）、internal_port（容器内端口）、access_url（容器访问地址）、flag（该实例专属的动态Flag）、status（容器状态：creating/running/stopped/expired/destroyed）、started_at（启动时间）、expired_at（过期时间）、destroyed_at（销毁时间）
        约束：配置user_id、challenge_id、status联合索引，快速查询用户的运行中容器，container_id唯一
3.  Pydantic模型设计（app/schemas目录）：
    - ChallengeCreate：管理员创建题目模型，包含所有必填字段，严格参数校验
    - ChallengeUpdate：管理员更新题目模型，所有字段可选
    - ChallengeResponse：题目响应模型，包含完整题目信息，用于列表和详情页
    - ContainerInstanceResponse：容器实例响应模型，包含容器状态、访问地址、剩余时间、所属题目信息
    - ContainerOperateRequest：容器操作请求模型，包含challenge_id，参数校验
4.  CRUD封装（app/crud目录）：
    - Challenge的CRUD：创建、更新、软删除、按ID查询、分页查询列表、按难度/分类筛选、启用/禁用题目
    - ContainerInstance的CRUD：创建、更新状态、按ID查询、按用户ID+题目ID查询运行中容器、查询所有过期未销毁的容器、按用户ID查询所有容器、销毁容器记录
    - 所有方法为异步函数，支持软删除过滤
5.  核心要求：
    - 所有模型包含完整的类型注解，严格的参数校验
    - 外键关联配置正确的ondelete约束，防止数据不一致
    - 动态Flag支持，预留占位符替换逻辑
    - 与已有项目的User模型、代码结构完全兼容
6.  交付内容：models、schemas、crud对应的完整代码文件，字段说明
```
---
##### 功能2：Docker容器管理核心服务封装
**AI生成提示词**：
```
请基于Docker SDK for Python 7.0+，为我的FastAPI项目封装一套安全的Docker容器管理核心服务，严格遵循以下要求：
1.  技术栈：Python 3.11+、Docker SDK for Python 7.0+、FastAPI
2.  服务封装位置：app/services/docker_service.py
3.  核心功能要求：
    - 初始化Docker客户端：支持通过宿主机/var/run/docker.sock连接，支持TCP连接，配置从环境变量读取，单例模式
    - 容器创建方法：create_container(challenge, user_id, dynamic_flag)
      核心要求：
      1.  生成唯一的容器名称：格式为ctf-{user_id}-{challenge_id}-{随机8位字符串}
      2.  严格的安全配置：禁止特权模式（privileged=False）、禁用所有Linux Capabilities（cap_drop=["ALL"]）、只读根文件系统（read_only=True）、禁止挂载宿主机敏感目录、禁止开启PID/IPC/UTS Namespace共享
      3.  资源限制：CPU限制、内存限制从题目配置读取，禁止超出上限
      4.  网络配置：加入独立的Docker桥接网络（ctf-challenge-network），禁止加入host网络，容器之间网络隔离
      5.  端口映射：随机生成宿主机端口（范围10000-60000），映射到容器内的题目端口，检查端口是否被占用，冲突则重新生成
      6.  动态Flag注入：将生成的专属Flag写入容器环境变量FLAG，同时支持写入容器内指定文件（如/flag）
      7.  健康检查：配置容器健康检查，确保题目服务正常启动
      8.  重启策略：no，禁止容器自动重启
    - 容器启动方法：start_container(container_id)，启动已创建的容器，返回启动结果
    - 容器停止方法：stop_container(container_id)，停止运行中的容器，返回结果
    - 容器销毁方法：remove_container(container_id)，强制停止并删除容器，清理相关资源，返回结果
    - 容器状态查询方法：get_container_status(container_id)，返回容器的运行状态、端口映射、资源使用情况
    - 批量清理过期容器方法：clean_expired_containers()，查询所有过期的容器，强制停止并删除，更新数据库状态
    - 端口占用检查方法：is_port_in_use(port)，检查宿主机端口是否被占用，返回布尔值
4.  安全要求：
    - 所有方法必须捕获Docker SDK的所有异常，返回友好的错误信息，禁止抛出未处理的异常
    - 禁止执行任何用户可控的Docker命令，所有参数必须经过严格校验，防止命令注入
    - 禁止容器访问宿主机Docker Daemon，禁止挂载/var/run/docker.sock到题目容器
    - 所有容器操作必须记录日志，包含操作人、容器ID、操作内容、操作结果
5.  核心要求：
    - 所有方法为异步兼容的同步函数，可被Celery异步任务调用
    - 代码结构清晰，函数职责单一，包含完整的docstring、类型注解、异常处理
    - 与已有项目的Challenge、ContainerInstance模型完全兼容
6.  交付内容：docker_service.py完整代码，Docker环境配置说明，安全配置说明，测试用例
```
---
##### 功能3：Celery异步任务与容器定时销毁服务
**AI生成提示词**：
```
请基于Celery 5.3+、Redis，为我的FastAPI项目封装容器管理相关的异步任务与定时任务，严格遵循以下要求：
1.  技术栈：Celery 5.3+、Redis 7.0+、FastAPI、Docker SDK for Python
2.  核心配置（app/core/celery_app.py）：
    - 初始化Celery应用，Broker和Backend使用Redis，配置从环境变量读取
    - 配置时区、任务序列化方式、结果过期时间、并发数
    - 配置定时任务调度器（Celery Beat），添加定时清理过期容器的任务
3.  异步任务封装（app/tasks/container_tasks.py）：
    - 异步创建并启动容器任务：create_and_start_container_task
      入参：user_id、challenge_id、dynamic_flag
      逻辑：调用Docker Service创建容器，启动容器，更新数据库容器实例状态，生成访问地址，处理所有异常，失败时回滚资源，记录日志
    - 异步停止并销毁容器任务：stop_and_remove_container_task
      入参：container_instance_id
      逻辑：查询容器实例，调用Docker Service销毁容器，更新数据库状态为destroyed，处理异常，记录日志
    - 定时清理过期容器任务：clean_expired_containers_task
      逻辑：每分钟执行一次，查询数据库中已过期且未销毁的容器，逐个调用销毁任务，更新数据库状态，记录清理结果
    - 定时清理已销毁容器记录任务：clean_destroyed_container_records_task
      逻辑：每天凌晨2点执行一次，删除7天前已销毁的容器记录，释放数据库空间
4.  核心要求：
    - 所有任务必须配置重试机制，创建容器失败时最多重试2次，重试间隔30秒
    - 所有任务必须处理异常，失败时记录详细错误日志，禁止任务崩溃
    - 定时任务必须配置正确的调度周期，清理任务必须加分布式锁，防止多实例重复执行
    - 任务执行状态可查询，支持获取任务执行结果
    - 与已有项目的Docker Service、CRUD、数据库模型完全兼容
5.  交付内容：celery_app.py、container_tasks.py完整代码，Celery启动命令，Beat配置说明，测试用例
```
---
##### 功能4：管理员题目管理接口与用户侧容器操作接口
**AI生成提示词**：
```
请基于我已有的FastAPI项目，生成题目管理与容器操作相关的完整接口，严格遵循以下要求：
1.  技术栈：FastAPI、SQLAlchemy 2.0+、Pydantic 2.0+、Celery
2.  接口路由分为两个模块：管理员题目管理接口、用户侧容器操作接口
3.  管理员题目管理接口（app/api/v1/admin/challenges.py）：
    - 所有接口必须依赖require_admin，仅管理员可访问
    - 创建题目接口：POST /api/v1/admin/challenges，接收ChallengeCreate模型，校验题目名称唯一性，创建题目，返回题目信息
    - 更新题目接口：PUT /api/v1/admin/challenges/{challenge_id}，接收ChallengeUpdate模型，更新题目信息，返回更新后的题目
    - 删除题目接口：DELETE /api/v1/admin/challenges/{challenge_id}，软删除题目，同时停止并销毁该题目的所有运行中容器，返回成功提示
    - 启用/禁用题目接口：PUT /api/v1/admin/challenges/{challenge_id}/status，修改题目is_active状态，禁用时停止所有运行中容器，返回成功提示
    - 题目列表接口：GET /api/v1/admin/challenges，支持分页、按标题/难度/分类/状态筛选，返回题目列表与总数
    - 题目详情接口：GET /api/v1/admin/challenges/{challenge_id}，返回题目完整信息
4.  用户侧容器操作接口（app/api/v1/challenges.py）：
    - 题目列表接口：GET /api/v1/challenges，仅返回已启用的题目，支持分页、按难度/分类筛选，返回题目列表，包含用户是否已完成该题目
    - 题目详情接口：GET /api/v1/challenges/{challenge_id}，返回已启用题目的详细信息，包含用户当前是否有运行中的该题目容器
    - 启动题目环境接口：POST /api/v1/challenges/{challenge_id}/start，依赖get_current_active_user
      核心逻辑：
      1.  校验题目是否启用，用户是否已有该题目的运行中容器，如有则直接返回现有容器信息
      2.  校验用户运行中的容器总数，限制最多同时运行3个容器，超出则禁止创建
      3.  生成该用户专属的动态Flag：格式为flag{md5(user_id+challenge_id+随机盐)}，随机盐从环境配置读取
      4.  调用Celery异步任务创建并启动容器，返回任务ID与提示信息
    - 停止题目环境接口：POST /api/v1/challenges/{challenge_id}/stop，依赖get_current_active_user
      逻辑：校验用户是否有该题目的运行中容器，调用Celery异步任务销毁容器，返回成功提示
    - 查询容器状态接口：GET /api/v1/challenges/{challenge_id}/container，依赖get_current_active_user
      逻辑：查询用户该题目的容器实例信息，返回容器状态、访问地址、剩余过期时间
    - 我的容器列表接口：GET /api/v1/my/containers，依赖get_current_active_user
      逻辑：返回当前用户所有的容器实例列表，包含所属题目信息、状态、过期时间
5.  核心要求：
    - 所有接口为异步函数，统一响应格式，统一异常处理
    - 严格的权限校验，杜绝越权操作，用户只能操作自己的容器
    - 严格的参数校验，防止非法输入
    - 所有操作记录详细日志，包含操作人、操作内容、操作结果
    - 与已有项目的ORM、Schemas、Docker Service、Celery任务完全兼容
6.  交付内容：challenges.py、admin/challenges.py完整代码，接口测试用例，权限说明
```
---
##### 功能5：前端题目管理、题目列表、容器操作页面开发
**AI生成提示词**：
```
请基于我已有的Vue3项目，生成CTF靶场相关的前端页面与逻辑，严格遵循以下要求：
1.  技术栈：Vue3 + <script setup>、Element Plus、Pinia、Vue Router、Axios、Markdown渲染组件（@kangc/v-md-editor）
2.  需开发的内容：
    - 接口封装（api/challenge.js、api/admin/challenge.js）：封装所有题目管理、容器操作相关的接口请求函数
    - 普通用户端页面：
      1.  题目列表页面（views/challenges/index.vue）：
          - 展示题目卡片列表，包含题目标题、难度、分类、积分、完成状态
          - 支持按难度、分类筛选，按积分排序
          - 点击题目卡片跳转到题目详情页
          - 适配PC端，响应式布局，卡片样式美观
      2.  题目详情页面（views/challenges/detail.vue）：
          - 展示题目标题、难度、积分、作者、描述（Markdown渲染）、提示
          - 容器操作区域：启动环境、停止环境按钮，展示容器状态、访问地址、剩余过期时间
          - Flag提交输入框与提交按钮
          - 容器日志查看入口
          - 所有异步操作有loading状态，操作结果有友好提示
      3.  我的容器页面（views/user/containers.vue）：
          - 表格展示当前用户的所有容器实例，包含所属题目、状态、访问地址、启动时间、过期时间、操作按钮
          - 支持按状态筛选，停止/销毁容器操作
    - 管理员端页面：
      1.  题目管理列表页面（views/admin/challenges/index.vue）：
          - 表格展示所有题目，包含标题、难度、分类、积分、状态、创建时间、操作按钮
          - 支持按标题、难度、分类、状态筛选，分页查询
          - 包含创建题目、编辑题目、删除题目、启用/禁用题目按钮
      2.  题目创建/编辑页面（views/admin/challenges/edit.vue）：
          - 表单包含题目标题、描述、难度、分类、积分、Docker镜像、容器端口、资源限制、运行时长、Flag模板、提示等字段
          - 表单校验完整，所有必填项有校验规则
          - 题目描述支持Markdown编辑与预览
          - 提交按钮，创建/编辑成功后跳转到题目列表页
    - 路由配置：配置普通用户和管理员的路由，管理员路由添加权限守卫，仅管理员可访问
3.  核心要求：
    - 所有页面使用Element Plus组件，样式统一，美观大方，适配PC端
    - 表单校验完整，所有输入项有对应的校验规则
    - 所有异步操作有loading状态，防止重复提交，错误信息友好提示
    - Markdown内容渲染正确，支持代码高亮
    - 代码组件化拆分，逻辑清晰，注释完整
    - 与后端接口完全适配，请求参数、响应格式完全匹配
4.  交付内容：接口封装文件、所有页面的完整代码、路由配置修改说明
```
---

### 阶段3：Flag提交与积分排名系统
**周期**：1周
**核心里程碑**：完成Flag校验、积分计算、排行榜、答题记录全流程闭环
**前置依赖**：阶段2全部完成，容器管理功能正常运行
**验收标准**：用户提交正确Flag可获得对应积分，排行榜实时更新，防重复提交、防作弊机制生效

#### 本阶段需开发的功能 & 对应AI代码生成提示词
---
##### 功能1：答题记录与积分流水ORM模型、Pydantic模型设计
**AI生成提示词**：
```
请基于我已有的FastAPI项目，生成答题记录与积分流水相关的完整代码，严格遵循以下要求：
1.  技术栈：SQLAlchemy 2.0+、Pydantic 2.0+
2.  ORM模型设计（app/models目录）：
    - 所有模型继承已有的Base基础模型（包含id、create_time、update_time、is_deleted软删除字段）
    - SolveRecord答题记录表：
        字段：id、user_id（外键关联User表，级联删除）、challenge_id（外键关联Challenge表，级联删除）、flag_submitted（提交的Flag）、is_correct（是否正确）、solve_time（答题耗时，单位秒）、ip_address（提交IP）、user_agent（提交UA）
        约束：user_id+challenge_id+is_correct=True 联合唯一索引，防止用户重复提交正确Flag获得积分，配置user_id、challenge_id索引
    - PointLog积分流水表：
        字段：id、user_id（外键关联User表，级联删除）、challenge_id（外键关联Challenge表，可为空）、point_change（积分变动值，可正可负）、balance（变动后积分余额）、reason（积分变动原因，如solve_challenge、penalty、admin_adjust）、operator_id（操作人ID，可为空）
        约束：配置user_id索引，支持快速查询用户积分流水
    - User模型扩展：在已有User表中添加total_point（总积分）、solved_count（已完成题目数）字段，用于排行榜排序
3.  Pydantic模型设计（app/schemas目录）：
    - FlagSubmitRequest：Flag提交请求模型，包含challenge_id、flag，严格参数校验
    - FlagSubmitResponse：Flag提交响应模型，包含是否正确、提示信息、获得积分
    - SolveRecordResponse：答题记录响应模型，包含题目信息、提交时间、是否正确、答题耗时
    - PointLogResponse：积分流水响应模型，包含积分变动、余额、原因、时间
    - RankUserResponse：排行榜用户响应模型，包含排名、用户名、昵称、总积分、完成题目数
4.  CRUD封装（app/crud目录）：
    - SolveRecord的CRUD：创建答题记录、按用户ID+题目ID查询正确答题记录、按用户ID查询所有答题记录、按题目ID查询答题记录
    - PointLog的CRUD：创建积分流水、按用户ID查询积分流水、统计用户总积分
    - 排行榜相关查询方法：按总积分降序查询用户列表，支持分页，计算用户排名
5.  核心要求：
    - 所有模型包含完整的类型注解，严格的参数校验
    - 外键关联配置正确的ondelete约束，防止数据不一致
    - 答题记录与积分流水不可修改、不可软删除，保证数据不可篡改
    - 与已有项目的User、Challenge模型完全兼容
6.  交付内容：models、schemas、crud对应的完整代码文件，字段说明
```
---
##### 功能2：Flag提交校验与积分管理接口
**AI生成提示词**：
```
请基于我已有的FastAPI项目，生成Flag提交、积分管理、排行榜相关的完整接口，严格遵循以下要求：
1.  技术栈：FastAPI、SQLAlchemy 2.0+、Pydantic 2.0+、Redis
2.  接口模块分为：用户侧Flag提交与查询接口、排行榜接口、管理员积分管理接口
3.  用户侧Flag提交接口（app/api/v1/challenges.py扩展）：
    - Flag提交接口：POST /api/v1/challenges/{challenge_id}/submit，依赖get_current_active_user
      核心逻辑：
      1.  校验题目是否启用，接收FlagSubmitRequest模型，校验参数
      2.  校验用户是否已完成该题目，已完成则直接返回提示，禁止重复获得积分
      3.  查询用户该题目的运行中容器，获取该容器专属的动态Flag，与提交的Flag比对
      4.  支持静态Flag校验，兼容静态Flag题目
      5.  创建答题记录，记录提交的Flag、是否正确、提交IP、UA、答题耗时
      6.  Flag正确：更新用户总积分、完成题目数，创建积分流水记录，返回成功提示与获得积分
      7.  Flag错误：返回错误提示，支持配置错误次数惩罚机制
      8.  接口限流：同一用户同一题目每分钟最多提交5次，防止暴力破解Flag
4.  答题记录与积分流水接口（app/api/v1/users.py扩展）：
    - 我的答题记录接口：GET /api/v1/me/solve-records，依赖get_current_active_user，支持分页、按是否正确筛选，返回答题记录列表与总数
    - 我的积分流水接口：GET /api/v1/me/point-logs，依赖get_current_active_user，支持分页，返回积分流水列表与总数
5.  排行榜接口（app/api/v1/rank.py）：
    - 总积分排行榜接口：GET /api/v1/rank/overall，支持分页，返回用户排名列表，包含排名、用户名、昵称、总积分、完成题目数
    - 我的排名接口：GET /api/v1/rank/me，依赖get_current_active_user，返回当前用户的排名、总积分、完成题目数
    - 排行榜数据使用Redis缓存，缓存时间5分钟，减轻数据库压力
6.  管理员积分管理接口（app/api/v1/admin/point.py）：
    - 所有接口依赖require_admin，仅管理员可访问
    - 用户积分调整接口：PUT /api/v1/admin/point/{user_id}/adjust，调整用户积分，创建积分流水记录，返回调整后的积分
    - 用户答题记录查询接口：GET /api/v1/admin/solve-records，支持按用户、题目、是否正确筛选，分页返回所有答题记录
7.  核心要求：
    - 所有接口为异步函数，统一响应格式，统一异常处理
    - 严格的权限校验，杜绝越权操作，防作弊机制完善
    - 数据库操作使用事务，保证积分更新、流水记录、答题记录的原子性，防止数据不一致
    - 排行榜缓存机制完善，数据更新时自动清除缓存
    - 所有操作记录详细日志，包含操作人、操作内容、操作结果
    - 与已有项目的ORM、Schemas完全兼容
8.  交付内容：扩展的challenges.py、users.py、新增的rank.py、admin/point.py完整代码，接口测试用例，防作弊说明
```
---
##### 功能3：前端Flag提交、答题记录、排行榜页面开发
**AI生成提示词**：
```
请基于我已有的Vue3项目，生成Flag提交、答题记录、排行榜相关的前端页面与逻辑，严格遵循以下要求：
1.  技术栈：Vue3 + <script setup>、Element Plus、Pinia、Vue Router、Axios
2.  需开发的内容：
    - 接口封装（api/rank.js、api/user.js扩展）：封装排行榜、答题记录、积分流水相关的接口请求函数
    - Flag提交组件（components/FlagSubmit.vue）：
      - 封装为独立组件，接收challenge_id作为props
      - 包含Flag输入框、提交按钮，表单校验
      - 提交成功/失败有对应的提示弹窗，正确Flag有成功动画提示
      - 提交中显示loading状态，防止重复提交
      - 集成到题目详情页面
    - 我的答题记录页面（views/user/solve-records.vue）：
      - 表格展示用户的所有答题记录，包含题目标题、难度、提交的Flag、是否正确、提交时间、答题耗时
      - 支持按是否正确筛选，分页查询
    - 我的积分流水页面（views/user/point-logs.vue）：
      - 表格展示用户的所有积分流水，包含积分变动、变动后余额、变动原因、操作时间
      - 支持分页查询
    - 总排行榜页面（views/rank/index.vue）：
      - 表格展示排行榜数据，包含排名、用户名、昵称、总积分、完成题目数
      - 前三名高亮显示，展示奖牌图标
      - 展示当前用户的排名信息，固定在页面顶部
      - 支持分页查询，页面定时刷新排行榜数据
    - 路由配置：添加答题记录、积分流水、排行榜的路由，配置路由守卫，未登录用户仅可访问排行榜
3.  核心要求：
    - 所有页面使用Element Plus组件，样式统一，美观大方，适配PC端
    - 表格数据分页正确，筛选功能正常
    - 所有异步操作有loading状态，错误信息友好提示
    - 排行榜前三名样式突出，视觉效果好
    - 代码组件化拆分，逻辑清晰，注释完整
    - 与后端接口完全适配，请求参数、响应格式完全匹配
4.  交付内容：接口封装扩展、Flag提交组件、所有页面的完整代码、路由配置修改说明
```
---

### 阶段4：SOC日志采集与基础审计模块
**周期**：2周
**核心里程碑**：完成容器全量日志采集、存储、检索、用户侧日志审计功能，用户可查看自己容器的访问日志
**前置依赖**：阶段3全部完成，Loki、Promtail服务正常部署运行
**验收标准**：容器的所有访问日志可正常采集、存储，用户可在平台查看自己容器的日志，支持关键词搜索、时间筛选

#### 本阶段需开发的功能 & 对应AI代码生成提示词
---
##### 功能1：Promtail日志采集配置开发
**AI生成提示词**：
```
请为我的SOC+CTF靶场平台生成一套完整的Promtail配置文件，严格遵循以下要求：
1.  版本：Promtail 2.9+，对接Loki 2.9+
2.  核心采集目标：
    - Docker容器日志：采集所有CTF题目容器的stdout/stderr日志，包括Nginx/Apache访问日志、应用日志
    - Suricata IDS告警日志：采集宿主机上Suricata输出的eve.json告警日志
    - 平台后端服务日志：采集FastAPI应用的运行日志
    - Nginx反向代理访问日志：采集宿主机Nginx的访问日志与错误日志
3.  配置核心要求：
    - 服务端配置：对接Loki的地址，配置从环境变量读取，支持基本认证
    - Docker容器日志采集：
      1.  使用Docker日志驱动采集，自动发现所有运行中的容器
      2.  自动添加标签：container_name、container_id、image_name、user_id、challenge_id（从容器名称/标签中提取）
      3.  过滤规则：仅采集镜像名称包含ctf-challenge的题目容器日志，排除平台自身服务的容器日志
      4.  日志解析：使用regex解析Nginx访问日志，提取remote_addr、request_method、request_uri、status、body_bytes_sent、http_user_agent、request_time等字段，转换为结构化日志
      5.  多行日志合并：配置多行规则，合并Java/Python异常栈等多行日志
    - Suricata告警日志采集：
      1.  采集eve.json文件，使用json解析器解析所有字段，提取alert、src_ip、dest_ip、proto、http等关键字段
      2.  添加标签：log_type=suricata_alert
    - 位置信息持久化：配置positions文件，记录日志采集位置，防止重启后重复采集
    - 日志保留与重试：配置发送失败重试机制，防止日志丢失
    - 全局配置：配置日志级别、hostname、刷新间隔
4.  交付内容：
    - 完整的promtail-config.yml配置文件
    - Docker Compose中Promtail服务的配置更新
    - 详细的配置说明、字段解析规则说明、采集验证方法
```
---
##### 功能2：Loki日志查询接口封装与日志审计接口
**AI生成提示词**：
```
请基于我已有的FastAPI项目，封装Loki HTTP API查询客户端，生成日志审计相关的完整接口，严格遵循以下要求：
1.  技术栈：FastAPI、Python 3.11+、httpx、Loki 2.9+
2.  核心封装（app/services/loki_service.py）：
    - 初始化Loki客户端：使用httpx异步客户端，对接Loki HTTP API，地址、认证信息从环境配置读取，单例模式
    - 日志查询方法：query_logs(query_expr, start_time, end_time, limit=1000, direction="backward")
      入参：LogQL查询表达式、开始时间、结束时间、返回条数、查询方向
      返回：解析后的结构化日志列表，包含时间戳、日志内容、标签信息
    - 按用户容器查询日志方法：query_user_container_logs(user_id, challenge_id=None, container_id=None, start_time=None, end_time=None, keyword=None, limit=1000)
      核心逻辑：生成对应的LogQL查询表达式，筛选对应用户的容器日志，支持按题目、容器ID、关键词、时间范围筛选，返回结构化日志
    - 按日志类型查询方法：query_suricata_alerts、query_nginx_access_logs，分别查询对应类型的日志，支持筛选条件
    - 日志统计方法：count_requests_by_status、count_requests_by_path，统计请求状态码、请求路径的分布情况
3.  接口开发：
    - 用户侧日志接口（app/api/v1/logs.py）：
      1.  我的容器日志查询接口：GET /api/v1/logs/container/{challenge_id}，依赖get_current_active_user
         入参：challenge_id、start_time、end_time、keyword、limit、page
         逻辑：调用Loki Service查询当前用户该题目容器的日志，支持分页、关键词搜索、时间范围筛选，返回结构化日志列表
      2.  我的容器访问统计接口：GET /api/v1/logs/container/{challenge_id}/stats，依赖get_current_active_user
         逻辑：统计该容器的请求总数、状态码分布、Top访问路径、Top请求IP，返回统计数据
    - 管理员日志接口（app/api/v1/admin/logs.py）：
      1.  全量容器日志查询接口：GET /api/v1/admin/logs/containers，依赖require_admin，支持按用户ID、题目ID、容器ID、关键词、时间范围筛选，返回日志列表
      2.  全量访问统计接口：GET /api/v1/admin/logs/stats，依赖require_admin，返回全局的请求统计、状态码分布、Top攻击IP等数据
4.  核心要求：
    - 所有方法为异步函数，使用httpx异步客户端，不阻塞FastAPI事件循环
    - 严格的权限校验：普通用户只能查询自己的容器日志，杜绝越权访问
    - LogQL查询表达式必须经过严格校验，防止注入攻击
    - 所有接口统一响应格式，统一异常处理，捕获Loki API的所有异常
    - 日志查询结果必须做分页处理，防止返回数据量过大导致性能问题
    - 与已有项目的容器模型、权限依赖完全兼容
5.  交付内容：loki_service.py、logs.py、admin/logs.py完整代码，Loki API对接说明，LogQL查询示例，接口测试用例
```
---
##### 功能3：前端日志审计页面开发
**AI生成提示词**：
```
请基于我已有的Vue3项目，生成SOC日志审计相关的前端页面与逻辑，严格遵循以下要求：
1.  技术栈：Vue3 + <script setup>、Element Plus、Pinia、Vue Router、Axios、ECharts 5.0+（用于统计图表）
2.  需开发的内容：
    - 接口封装（api/logs.js、api/admin/logs.js）：封装所有日志查询、统计相关的接口请求函数
    - 用户侧页面：
      1.  容器日志审计页面（views/soc/container-logs.vue）：
          - 接收challenge_id作为路由参数，展示对应题目容器的日志
          - 日志查询区域：时间范围选择器、关键词搜索输入框、查询按钮、刷新按钮
          - 日志展示区域：表格展示日志列表，包含时间戳、日志内容、来源，支持日志内容高亮关键词
          - 统计图表区域：使用ECharts绘制请求状态码分布饼图、请求趋势折线图、Top访问路径柱状图
          - 支持日志自动刷新，可配置刷新间隔
          - 支持日志内容复制、展开查看完整内容
      2.  我的日志总览页面（views/soc/my-logs.vue）：
          - 展示当前用户所有容器的日志统计总览，包含总请求数、攻击告警数、Top访问路径
          - 容器列表，点击可跳转到对应容器的日志审计页面
    - 管理员侧页面：
      1.  全量日志检索页面（views/admin/soc/log-search.vue）：
          - 高级检索区域：用户ID、题目ID、容器ID、时间范围、关键词、日志类型筛选
          - 日志表格展示，支持分页、关键词高亮、详情展开
          - 支持日志导出功能
      2.  全局访问统计页面（views/admin/soc/access-stats.vue）：
          - 使用ECharts绘制全局请求趋势图、状态码分布图、Top攻击IP、Top访问路径、热门题目访问统计
          - 数据支持按时间范围筛选，自动刷新
    - 路由配置：添加用户侧和管理员侧的日志相关路由，配置权限守卫，仅管理员可访问管理员页面
3.  核心要求：
    - 所有页面使用Element Plus组件，ECharts图表样式美观，适配PC端
    - 日志查询功能完整，关键词高亮正确，时间筛选逻辑正常
    - 图表数据渲染正确，支持自适应缩放
    - 所有异步操作有loading状态，错误信息友好提示
    - 代码组件化拆分，将日志表格、统计图表封装为独立组件，可复用
    - 与后端接口完全适配，请求参数、响应格式完全匹配
4.  交付内容：接口封装文件、所有页面的完整代码、可复用组件代码、路由配置修改说明
```
---

### 阶段5：IDS告警与攻击链可视化模块
**周期**：2周
**核心里程碑**：完成Suricata IDS部署、攻击检测、告警管理、攻击链可视化核心SOC功能
**前置依赖**：阶段4全部完成，Suricata服务正常部署运行
**验收标准**：用户的攻击行为可被Suricata检测并产生告警，平台可展示告警信息，生成攻击链时序图

#### 本阶段需开发的功能 & 对应AI代码生成提示词
---
##### 功能1：Suricata部署配置与Web攻击规则优化
**AI生成提示词**：
```
请为我的SOC+CTF靶场平台生成一套完整的Suricata 7.0+部署配置与Web攻击检测规则，严格遵循以下要求：
1.  核心目标：针对CTF Web题目场景，优化Suricata配置，精准检测SQL注入、XSS、命令注入、目录遍历、文件上传、webshell连接等常见Web攻击行为，减少误报
2.  配置文件要求：
    - suricata.yaml主配置文件：
      1.  配置监听接口：监听Docker桥接网络接口，捕获所有CTF题目容器的进出流量
      2.  运行模式：IDS模式，开启流追踪、TCP会话重组
      3.  应用层协议解析：开启HTTP、FTP、TLS协议解析，重点优化HTTP协议解析，提取请求方法、URI、请求体、响应码、User-Agent等字段
      4.  规则配置：加载Emerging Threats开源规则集，加载自定义Web攻击规则集，禁用误报率高的规则
      5.  日志输出：开启eve.json日志输出，配置输出所有告警、HTTP、流事件，JSON格式，日志文件持久化到宿主机目录
      6.  性能优化：配置合理的线程数、流内存大小，适配单机部署场景
      7.  规则阈值配置：配置告警抑制，防止同一攻击产生大量重复告警
    - 自定义Web攻击规则文件（ctf-web.rules）：
      1.  SQL注入检测规则：检测GET/POST请求中的SQL注入关键字、联合查询、报错注入、盲注特征
      2.  XSS检测规则：检测请求中的XSS payload、脚本标签、事件处理函数、javascript伪协议
      3.  命令注入检测规则：检测请求中的系统命令执行特征、管道符、重定向符、命令拼接关键字
      4.  目录遍历检测规则：检测../、./等目录遍历特征、敏感文件路径访问
      5.  文件上传检测规则：检测webshell文件上传、恶意文件类型、php/jsp/asp等脚本文件上传
      6.  敏感路径访问规则：检测后台管理路径、phpinfo、环境变量泄露、备份文件访问
      7.  所有规则必须包含sid、rev、msg、classtype、priority、reference等必填字段，sid范围自定义，避免与官方规则冲突
3.  Docker部署配置：
    - 生成Suricata的Docker Compose配置，使用官方镜像，固定版本
    - 配置网络模式为host，捕获宿主机所有网络接口流量
    - 挂载配置文件、规则文件、日志目录到宿主机，持久化数据
    - 配置重启策略，开启特权模式（仅用于网络流量捕获）
4.  交付内容：
    - 完整的suricata.yaml主配置文件
    - 自定义ctf-web.rules规则集文件
    - Docker Compose中Suricata服务的配置更新
    - Promtail配置更新，适配Suricata告警日志采集
    - 详细的配置说明、规则说明、部署启动命令、告警验证方法
```
---
##### 功能2：告警管理ORM模型、告警解析服务与接口开发
**AI生成提示词**：
```
请基于我已有的FastAPI项目，生成IDS告警管理相关的完整代码，严格遵循以下要求：
1.  技术栈：FastAPI、SQLAlchemy 2.0+、Pydantic 2.0+、Loki、Celery
2.  ORM模型设计（app/models目录）：
    - 所有模型继承已有的Base基础模型
    - Alert告警表：
        字段：id、alert_id（告警唯一ID，UUID）、user_id（外键关联User表，可为空）、challenge_id（外键关联Challenge表，可为空）、container_id（Docker容器ID）、src_ip（源IP）、dest_ip（目标IP）、src_port（源端口）、dest_port（目标端口）、protocol（协议）、alert_type（告警类型：sqli/xss/cmd_injection/path_traversal/file_upload等）、alert_severity（告警级别：info/low/medium/high/critical）、alert_message（告警描述）、rule_id（Suricata规则ID）、request_info（HTTP请求信息，JSON格式，包含请求方法、URI、请求头、请求体）、raw_log（原始告警日志，JSON格式）、is_read（是否已读）、event_time（告警发生时间）
        约束：alert_id唯一，配置user_id、challenge_id、alert_severity、event_time索引，快速查询与筛选
3.  Pydantic模型设计（app/schemas目录）：
    - AlertResponse：告警响应模型，包含完整的告警信息、所属用户、题目信息
    - AlertQueryRequest：告警查询请求模型，支持按用户、题目、告警类型、级别、时间范围、是否已读筛选
    - AlertStatsResponse：告警统计响应模型，包含告警总数、各级别告警数量、各类型告警数量、Top攻击IP、Top受攻击题目
4.  告警解析服务（app/services/alert_service.py）：
    - 告警解析方法：parse_suricata_alert(raw_alert)，解析Suricata eve.json告警日志，提取关键字段，匹配对应的用户、题目、容器，生成告警对象
    - 告警入库方法：save_alert(alert_obj)，将解析后的告警存入数据库，去重处理，防止重复入库
    - 批量告警同步方法：sync_alerts_from_loki(start_time, end_time)，从Loki中查询Suricata告警日志，批量解析入库，返回同步数量
    - 告警查询方法：query_alerts(query_params, page, limit)，按筛选条件查询告警列表，支持分页
    - 告警统计方法：get_alert_stats(start_time, end_time, user_id=None)，统计告警数据，返回统计结果
    - 告警标记已读方法：mark_alert_as_read(alert_id, user_id=None)，标记告警为已读，普通用户只能标记自己的告警
5.  Celery定时任务（app/tasks/alert_tasks.py）：
    - 告警同步定时任务：sync_alerts_task，每分钟执行一次，从Loki同步最近5分钟的Suricata告警，解析入库，记录同步日志
    - 告警清理定时任务：clean_expired_alerts_task，每天凌晨3点执行一次，删除30天前的告警数据，释放数据库空间
6.  接口开发：
    - 用户侧告警接口（app/api/v1/alerts.py）：
      1.  我的告警列表接口：GET /api/v1/alerts，依赖get_current_active_user，支持按题目、告警类型、级别、时间范围、是否已读筛选，分页返回当前用户的告警列表
      2.  告警详情接口：GET /api/v1/alerts/{alert_id}，依赖get_current_active_user，返回告警详情，校验告警所属用户，防止越权
      3.  标记告警已读接口：PUT /api/v1/alerts/{alert_id}/read，依赖get_current_active_user，标记告警为已读
      4.  我的告警统计接口：GET /api/v1/alerts/stats，依赖get_current_active_user，返回当前用户的告警统计数据，支持按时间范围筛选
    - 管理员侧告警接口（app/api/v1/admin/alerts.py）：
      1.  全量告警列表接口：GET /api/v1/admin/alerts，依赖require_admin，支持所有筛选条件，分页返回全量告警
      2.  全局告警统计接口：GET /api/v1/admin/alerts/stats，依赖require_admin，返回全局告警统计数据，支持按时间范围筛选
7.  核心要求：
    - 所有方法为异步函数，统一响应格式，统一异常处理
    - 严格的权限校验：普通用户只能查看和操作自己的告警，杜绝越权访问
    - 告警解析准确，能正确匹配到对应的用户和题目容器
    - 定时任务加分布式锁，防止多实例重复执行
    - 与已有项目的Loki Service、容器模型、用户模型完全兼容
8.  交付内容：models、schemas、alert_service.py、alert_tasks.py、alerts.py、admin/alerts.py完整代码，接口测试用例
```
---
##### 功能3：攻击链关联与可视化接口开发
**AI生成提示词**：
```
请基于我已有的FastAPI项目，生成攻击链关联与可视化相关的接口，严格遵循以下要求：
1.  技术栈：FastAPI、SQLAlchemy 2.0+、Pydantic 2.0+
2.  核心目标：基于用户容器的访问日志与IDS告警，按时间线关联用户的攻击行为，生成攻击链时序数据，用于前端可视化
3.  攻击链服务封装（app/services/attack_chain_service.py）：
    - 攻击链节点定义：定义攻击链节点类型，包含：信息探测、目录扫描、漏洞探测、攻击尝试、攻击成功、权限提升、数据窃取等
    - 攻击链生成方法：generate_attack_chain(user_id, challenge_id, container_id=None, start_time=None, end_time=None)
      核心逻辑：
      1.  查询对应用户容器的所有访问日志与IDS告警，按时间升序排序
      2.  解析每个日志与告警事件，提取请求时间、请求方法、请求路径、Payload、告警类型、告警级别
      3.  对事件进行分类，映射到对应的攻击链节点类型，给每个节点分配权重与阶段
      4.  关联事件之间的因果关系，比如目录扫描后发现漏洞路径，然后发起攻击尝试
      5.  生成结构化的攻击链时序数据，包含：时间线、节点列表、节点关联关系、攻击阶段总结、攻击成功率评估
    - 攻击阶段识别方法：identify_attack_phase(event)，根据事件特征识别对应的攻击阶段，返回阶段类型与描述
    - 攻击行为总结方法：summarize_attack_behavior(attack_chain_nodes)，基于攻击链节点，生成用户攻击行为的总结报告，包含攻击手法、攻击目标、成功次数、失败原因
4.  接口开发（app/api/v1/attack-chain.py）：
    - 生成攻击链接口：GET /api/v1/attack-chain/{challenge_id}，依赖get_current_active_user
      入参：challenge_id、container_id、start_time、end_time
      逻辑：调用Attack Chain Service生成当前用户该题目容器的攻击链数据，返回结构化的攻击链时序数据
    - 攻击行为总结接口：GET /api/v1/attack-chain/{challenge_id}/summary，依赖get_current_active_user
      逻辑：返回用户对该题目的攻击行为总结报告、攻击阶段统计、攻击手法分析
    - 管理员攻击链查询接口：GET /api/v1/admin/attack-chain/{user_id}/{challenge_id}，依赖require_admin
      逻辑：返回指定用户对指定题目的攻击链数据与行为总结
5.  核心要求：
    - 所有方法为异步函数，统一响应格式，统一异常处理
    - 严格的权限校验，普通用户只能查询自己的攻击链数据，杜绝越权访问
    - 攻击链生成逻辑准确，事件关联合理，符合Web攻击的时序特征
    - 返回的数据结构适配前端ECharts时序图、关系图的渲染要求
    - 与已有项目的日志服务、告警服务、容器模型完全兼容
6.  交付内容：attack_chain_service.py、attack-chain.py、admin/attack-chain.py完整代码，数据结构说明，接口测试用例
```
---
##### 功能4：前端告警中心与攻击链可视化页面开发
**AI生成提示词**：
```
请基于我已有的Vue3项目，生成IDS告警中心与攻击链可视化相关的前端页面与逻辑，严格遵循以下要求：
1.  技术栈：Vue3 + <script setup>、Element Plus、Pinia、Vue Router、Axios、ECharts 5.0+（用于时序图、关系图、统计图表）
2.  需开发的内容：
    - 接口封装（api/alert.js、api/attackChain.js、api/admin/alert.js、api/admin/attackChain.js）：封装所有告警查询、攻击链生成相关的接口请求函数
    - 用户侧页面：
      1.  告警中心页面（views/soc/alerts.vue）：
          - 告警筛选区域：题目选择、告警类型、告警级别、时间范围选择器、关键词搜索、是否已读筛选
          - 告警统计卡片：展示总告警数、高危告警数、中危告警数、低危告警数
          - 告警列表表格：展示告警时间、告警类型、级别、源IP、目标容器、告警描述、是否已读、操作按钮
          - 告警详情弹窗：点击告警列表的详情按钮，弹窗展示告警的完整信息，包括请求信息、原始日志、攻击建议
          - 批量操作：支持批量标记已读、批量删除
          - 支持分页、自动刷新，未读告警高亮显示
      2.  攻击链可视化页面（views/soc/attack-chain.vue）：
          - 接收challenge_id作为路由参数，选择对应题目容器
          - 时间范围选择器、生成攻击链按钮
          - 攻击阶段总览：卡片展示攻击阶段、事件数量、成功次数
          - 攻击链时序图：使用ECharts绘制时序图，展示攻击事件的时间线、事件类型、级别，点击事件可查看详情
          - 攻击行为关系图：使用ECharts绘制关系图，展示攻击路径、请求路径之间的关联关系
          - 攻击行为总结报告区域：展示攻击手法分析、攻击阶段总结、成功率评估
    - 管理员侧页面：
      1.  全局告警监控页面（views/admin/soc/alert-monitor.vue）：
          - 全局告警统计大屏，展示告警总数、各级别告警数量、告警趋势图、Top攻击IP、Top攻击类型、Top受攻击题目
          - 实时告警列表，展示最新的告警信息，自动刷新
          - 高级筛选功能，支持按用户、题目、IP、告警类型等筛选
      2.  用户攻击链分析页面（views/admin/soc/user-attack-chain.vue）：
          - 支持选择用户和题目，生成对应的攻击链可视化图表
          - 展示用户的完整攻击行为分析报告，支持导出
    - 路由配置：添加用户侧和管理员侧的相关路由，配置权限守卫
3.  核心要求：
    - 所有页面使用Element Plus组件，ECharts图表样式美观、交互流畅，适配PC端大屏
    - 告警筛选功能完整，详情展示清晰，未读告警提示明显
    - 攻击链可视化图表渲染正确，交互友好，支持缩放、点击查看详情
    - 所有异步操作有loading状态，错误信息友好提示
    - 代码组件化拆分，将告警表格、时序图、关系图封装为独立可复用组件
    - 与后端接口完全适配，请求参数、响应格式完全匹配
4.  交付内容：接口封装文件、所有页面的完整代码、可复用组件代码、路由配置修改说明
```
---

### 阶段6：仪表盘与可视化大屏、平台优化
**周期**：1周
**核心里程碑**：完成SOC态势仪表盘、Grafana集成、平台性能与安全优化
**前置依赖**：阶段5全部完成，Grafana服务正常运行
**验收标准**：平台首页可展示完整的态势仪表盘，Grafana图表正常嵌入，平台性能与安全性达到生产标准

#### 本阶段需开发的功能 & 对应AI代码生成提示词
---
##### 功能1：全局态势统计接口与Grafana仪表盘配置
**AI生成提示词**：
```
请为我的SOC+CTF靶场平台生成全局态势统计接口与Grafana仪表盘配置，严格遵循以下要求：
1.  技术栈：FastAPI、Grafana 10.4+、Loki 2.9+
2.  全局态势统计接口（app/api/v1/dashboard.py）：
    - 全局态势总览接口：GET /api/v1/dashboard/overview，无需鉴权（只读）
      返回数据：平台总用户数、在线用户数、总题目数、运行中容器数、总答题次数、总攻击请求数、总告警数、高危告警数
    - 平台运营统计接口：GET /api/v1/dashboard/operation-stats，依赖require_admin
      返回数据：用户注册趋势、题目完成率、Top 10完成题目、Top 10活跃用户、容器启动次数统计
    - SOC安全态势接口：GET /api/v1/dashboard/security-stats，依赖require_admin
      返回数据：告警趋势、攻击类型分布、Top攻击IP、Top受攻击题目、请求来源地域分布
    - 个人态势接口：GET /api/v1/dashboard/my-stats，依赖get_current_active_user
      返回数据：当前用户的总积分、排名、已完成题目数、总攻击请求数、触发告警数、最近答题记录、最近告警
3.  Grafana仪表盘配置：
    - 生成2个Grafana仪表盘JSON模型：
      1.  全局SOC安全态势仪表盘：
          - 包含面板：总请求数趋势图、告警数量趋势图、攻击类型分布饼图、告警级别分布饼图、Top攻击IP柱状图、Top受攻击容器表格、实时告警列表
          - 数据源：Loki，适配已有的Promtail采集的日志与告警标签
          - 时间范围：支持快速选择最近1小时、1天、7天、30天
          - 自动刷新间隔：5秒、1分钟、5分钟可选
      2.  容器资源与访问监控仪表盘：
          - 包含面板：容器CPU/内存使用率趋势图、容器请求数趋势图、状态码分布饼图、访问日志表格
          - 支持按用户、题目、容器筛选
          - 数据源：Loki、Docker驱动
    - 配置Grafana匿名只读访问，允许iframe嵌入到前端平台
    - 配置Grafana与Loki数据源的对接，确保面板数据正常渲染
4.  核心要求：
    - 所有接口为异步函数，统一响应格式，统一异常处理
    - 统计接口使用Redis缓存，减轻数据库压力，缓存时间可配置
    - Grafana仪表盘JSON模型可直接导入使用，面板配置合理，可视化效果好
    - 与已有项目的数据库模型、Loki服务完全兼容
5.  交付内容：dashboard.py完整代码、2个Grafana仪表盘JSON模型、Grafana配置说明、iframe嵌入方法说明
```
---
##### 功能2：前端态势仪表盘与Grafana集成页面开发
**AI生成提示词**：
```
请基于我已有的Vue3项目，生成态势仪表盘与Grafana集成相关的前端页面，严格遵循以下要求：
1.  技术栈：Vue3 + <script setup>、Element Plus、Pinia、Vue Router、Axios、ECharts 5.0+
2.  需开发的内容：
    - 接口封装（api/dashboard.js）：封装所有态势统计相关的接口请求函数
    - 平台首页仪表盘（views/dashboard/index.vue）：
      - 分为普通用户视图和管理员视图，自动根据用户角色切换
      - 普通用户视图：
        1.  个人数据卡片：总积分、当前排名、已完成题目数、触发告警数
        2.  最近答题记录表格
        3.  最近告警列表
        4.  题目完成情况统计图表
        5.  热门题目推荐列表
      - 管理员视图：
        1.  平台总览数据卡片：总用户数、在线用户数、总题目数、运行中容器数、总告警数
        2.  用户注册趋势图、题目完成率统计
        3.  告警趋势图、攻击类型分布图
        4.  实时告警列表、活跃用户列表
      - 页面样式美观，适配PC端大屏，卡片布局合理，视觉效果好
    - SOC安全态势大屏页面（views/soc/security-dashboard.vue）：
      - 全屏大屏布局，深色主题，适合监控大屏展示
      - 嵌入Grafana全局SOC安全态势仪表盘，使用iframe自适应填充
      - 顶部展示平台名称、当前时间、总告警数、高危告警数
      - 支持全屏切换、自动刷新
    - 容器监控页面（views/admin/soc/container-monitor.vue）：
      - 嵌入Grafana容器资源与访问监控仪表盘
      - 支持按用户、题目、容器筛选，筛选条件同步到Grafana仪表盘
    - 路由配置：添加仪表盘相关路由，配置权限守卫，管理员页面仅管理员可访问
3.  核心要求：
    - 所有页面使用Element Plus组件，ECharts图表样式美观，适配PC端大屏
    - Grafana iframe嵌入正常，自适应宽高，无跨域问题
    - 普通用户与管理员视图切换正确，权限控制严格
    - 所有异步操作有loading状态，数据自动刷新
    - 代码组件化拆分，逻辑清晰，注释完整
    - 与后端接口完全适配，请求参数、响应格式完全匹配
4.  交付内容：接口封装文件、所有页面的完整代码、路由配置修改说明
```
---
##### 功能3：平台性能优化与安全加固
**AI生成提示词**：
```
请为我的FastAPI+Vue3 SOC+CTF靶场平台生成完整的性能优化与安全加固方案，包含可直接落地的代码实现，严格遵循以下要求：
1.  后端性能优化：
    - 数据库优化：
      1.  为所有高频查询字段添加合适的索引，生成索引优化SQL语句
      2.  优化慢查询SQL，使用EXPLAIN分析查询计划，生成优化后的CRUD方法
      3.  配置数据库连接池，优化连接数、超时时间，生成SQLAlchemy连接池配置
    - 接口缓存优化：
      1.  为排行榜、仪表盘统计、题目列表等高频读接口添加Redis缓存，生成缓存装饰器与缓存管理代码
      2.  配置缓存过期时间，数据更新时自动清除对应缓存，防止数据不一致
    - 接口限流优化：
      1.  为所有接口添加全局限流，基于Redis实现令牌桶算法，防止CC攻击
      2.  为登录、Flag提交、容器启动等敏感接口配置更严格的限流规则，生成限流中间件代码
2.  后端安全加固：
    - 输入输出安全：
      1.  全局XSS防护中间件，过滤用户输入中的恶意脚本，生成中间件代码
      2.  SQL注入防护：严格使用ORM参数化查询，禁止字符串拼接SQL，生成SQL注入检测与拦截代码
      3.  路径遍历防护：校验所有用户传入的路径参数，防止路径遍历攻击，生成校验工具函数
    - 权限加固：
      1.  全局越权检测中间件，校验所有涉及用户资源的接口，确保用户只能操作自己的资源，生成中间件代码
      2.  敏感操作日志审计，记录所有管理员操作、用户容器操作、积分调整操作，生成日志审计装饰器代码
    - 容器安全加固：
      1.  优化Docker容器安全配置，进一步加固容器，防止容器逃逸，生成更新后的Docker Service代码
      2.  容器资源限制严格校验，防止用户恶意占用资源，生成资源限制校验代码
    - HTTPS强制跳转、HSTS配置，生成FastAPI HTTPS中间件代码
3.  前端性能优化：
    - 打包优化：配置Vite打包优化，开启代码分割、懒加载、压缩、tree-shaking，生成优化后的vite.config.js
    - 路由懒加载：所有页面路由配置懒加载，减少首屏加载时间，生成更新后的路由配置
    - 静态资源优化：配置图片压缩、CDN加速，生成优化配置
4.  前端安全加固：
    - 前端XSS防护：配置CSP内容安全策略，生成Vite与Nginx的CSP配置
    - 前端权限控制：完善路由守卫，防止未授权用户访问敏感页面，生成更新后的路由守卫代码
    - Token安全：配置HttpOnly、Secure Cookie存储Token，防止XSS窃取Token，生成Token管理优化代码
5.  核心要求：
    - 所有优化代码必须与已有项目完全兼容，可直接替换原有代码
    - 所有安全加固代码必须经过严格测试，不影响正常业务功能
    - 所有配置都有详细的说明，包含优化原理、效果预期
6.  交付内容：
    - 后端性能优化与安全加固的完整代码（中间件、装饰器、工具函数、配置更新）
    - 前端性能优化与安全加固的完整代码（vite配置、路由配置、工具函数更新）
    - 数据库索引优化SQL语句
    - 详细的优化说明、加固说明、部署配置方法
```
---

### 阶段7：上线部署与运维文档、测试
**周期**：1周
**核心里程碑**：完成平台生产环境部署、全流程测试、漏洞修复、项目文档编写
**前置依赖**：阶段6全部完成，平台所有功能开发完毕
**验收标准**：平台可在生产服务器稳定运行，全流程功能正常，无高危漏洞，文档完整

#### 本阶段需开发的功能 & 对应AI代码生成提示词
---
##### 功能1：生产环境Docker Compose全量编排与Nginx配置
**AI生成提示词**：
```
请为我的SOC+CTF靶场平台生成完整的生产环境Docker Compose全量编排文件与Nginx反向代理配置，严格遵循以下要求：
1.  技术栈：Docker 25+、Docker Compose 2.20+、Nginx 1.25+
2.  核心要求：
    - 编排文件包含平台所有服务：FastAPI后端、Vue3前端、PostgreSQL、Redis、Celery Worker、Celery Beat、Loki、Promtail、Grafana、Suricata
    - 所有服务使用固定版本镜像，禁止使用latest标签
    - 所有服务配置统一的桥接网络，服务之间通过服务名互相访问，禁止暴露不必要的端口到公网
    - 所有敏感配置（账号密码、密钥、Token）通过.env文件注入，禁止硬编码
    - 所有需要持久化的数据都配置volume挂载到宿主机，防止数据丢失
    - 所有服务配置重启策略：unless-stopped，服务崩溃自动重启
    - 所有服务配置健康检查，确保服务正常运行后再对外提供服务
    - 资源限制：为每个服务配置合理的CPU、内存限制，防止单个服务占用过多资源
3.  服务配置细节：
    - FastAPI后端服务：使用Python官方镜像，构建生产环境镜像，配置Gunicorn+Uvicorn异步部署，多worker进程，仅暴露内部端口，不对外暴露
    - Vue3前端服务：使用Nginx镜像，构建多阶段构建镜像，打包后的前端静态文件放入Nginx，仅暴露内部80端口
    - PostgreSQL、Redis、Loki、Grafana、Suricata服务：仅暴露内部端口，禁止直接对公网暴露，通过Nginx反向代理提供访问
    - Celery Worker、Celery Beat服务：无端口暴露，后台运行，配置日志持久化
4.  Nginx反向代理配置：
    - 生产环境Nginx配置，支持HTTPS，配置Let's Encrypt SSL证书，强制HTTP跳转HTTPS
    - 配置HSTS、CSP、X-Frame-Options等安全响应头，防止Web攻击
    - 反向代理配置：
      1.  前端静态资源：/ 路径代理到前端Nginx服务
      2.  后端API：/api 路径代理到FastAPI后端服务，配置请求头转发、超时配置
      3.  Grafana：/grafana 路径代理到Grafana服务，配置子路径适配
      4.  禁止访问敏感路径、隐藏Nginx版本号
    - 配置请求限流、连接数限制，防止CC攻击
    - 配置访问日志与错误日志，日志格式适配Promtail采集
5.  交付内容：
    - 完整的生产环境docker-compose.yml文件
    - 后端Dockerfile、前端Dockerfile多阶段构建文件
    - 生产环境Nginx配置文件（nginx.conf、default.conf）
    - .env生产环境变量模板
    - 详细的生产环境部署步骤、服务器配置要求、SSL证书配置方法、启动与停止命令
```
---
##### 功能2：全流程测试用例与安全渗透测试方案
**AI生成提示词**：
```
请为我的SOC+CTF靶场平台生成完整的全流程功能测试用例与安全渗透测试方案，严格遵循以下要求：
1.  功能测试用例：
    - 覆盖平台所有功能模块，包含：用户认证模块、题目管理模块、容器管理模块、Flag提交模块、排行榜模块、日志审计模块、告警管理模块、攻击链模块、仪表盘模块
    - 每个模块包含：测试场景、测试步骤、预期结果、实际结果、测试状态、优先级
    - 包含正常流程测试、异常流程测试、边界条件测试、并发测试
    - 重点测试场景：
      1.  用户注册/登录/权限控制全流程
      2.  管理员题目创建、用户容器启动/自动销毁全流程
      3.  Flag提交、积分计算、排行榜更新全流程
      4.  日志采集、查询、权限控制全流程
      5.  IDS告警检测、攻击链生成全流程
      6.  并发容器启动、并发Flag提交测试
2.  安全渗透测试方案：
    - 测试目标：发现平台的高危安全漏洞，确保平台上线后无安全风险
    - 测试范围：Web接口、前端页面、Docker容器、基础设施
    - 测试项：
      1.  认证与权限测试：越权访问、垂直越权、水平越权、未授权访问、弱口令、暴力破解、JWT密钥泄露、Token伪造
      2.  注入攻击测试：SQL注入、NoSQL注入、命令注入、LogQL注入、XSS注入、CSRF攻击
      3.  容器安全测试：容器逃逸、权限提升、宿主机资源访问、Docker Daemon未授权访问
      4.  业务逻辑漏洞测试：Flag作弊、重复提交、积分篡改、容器越权操作、资源滥用
      5.  敏感信息泄露测试：环境变量泄露、源码泄露、备份文件、日志泄露、错误信息泄露
      6.  拒绝服务攻击测试：CC攻击、资源耗尽攻击、容器批量创建攻击
    - 每个测试项包含：测试方法、测试步骤、风险等级、修复建议
3.  自动化测试脚本：
    - 生成基于pytest的后端接口自动化测试脚本，覆盖所有核心接口
    - 生成接口压力测试脚本，基于locust，测试平台并发性能
4.  交付内容：
    - 完整的功能测试用例Excel表格（可直接使用）
    - 详细的安全渗透测试方案文档，包含所有测试项、测试方法、修复建议
    - pytest接口自动化测试脚本
    - locust压力测试脚本
    - 测试环境搭建说明、测试执行步骤、漏洞修复验证方法
```
---
##### 功能3：项目完整文档编写
**AI生成提示词**：
```
请为我的SOC+CTF靶场平台生成一套完整的项目文档，严格遵循以下要求：
1.  文档整体结构清晰，内容完整，包含以下文档：
    - 项目介绍文档（README.md）
    - 开发环境搭建文档
    - 生产环境部署文档
    - 用户使用手册（普通用户版）
    - 管理员使用手册
    - API接口文档
    - 项目架构设计文档
    - 二次开发指南
2.  每个文档的核心要求：
    - 项目介绍文档（README.md）：
      包含项目简介、功能亮点、技术栈、项目架构图、快速启动命令、功能截图、开源协议、联系方式
      语言简洁明了，适合放在GitHub首页
    - 开发环境搭建文档：
      包含开发环境要求、前置依赖安装步骤、项目克隆、前后端开发环境启动步骤、基础设施启动步骤、常见问题解决
      步骤详细，新手可按步骤一步步搭建成功
    - 生产环境部署文档：
      包含服务器配置要求、操作系统要求、域名与SSL证书准备、Docker环境安装、生产环境部署步骤、配置修改说明、启动与停止命令、运维监控方法、备份与恢复方法、常见故障排查
    - 用户使用手册（普通用户版）：
      包含平台注册登录、题目查看、环境启动、Flag提交、日志查看、告警查看、攻击链分析、排行榜查看的详细操作步骤，配图说明
    - 管理员使用手册：
      包含管理员账号登录、题目管理、用户管理、容器管理、积分管理、日志审计、告警监控、仪表盘查看的详细操作步骤，配图说明
    - API接口文档：
      包含所有接口的详细说明，接口地址、请求方法、请求参数、响应格式、权限要求、错误码说明，按模块分类
    - 项目架构设计文档：
      包含项目整体架构、技术选型说明、模块划分、数据库表结构设计、核心业务流程、安全设计、SOC功能设计
    - 二次开发指南：
      包含项目代码结构说明、新增题目开发方法、新增接口开发方法、前端页面新增方法、Suricata规则自定义方法、Grafana面板自定义方法
3.  核心要求：
    - 所有文档使用Markdown格式，排版规范，层级清晰，配图说明
    - 内容准确，与项目实际代码、功能完全一致
    - 语言通俗易懂，步骤详细，新手可按文档完成部署、使用、二次开发
4.  交付内容：
    - 所有文档的Markdown源文件，按目录分类
    - 文档中用到的架构图、流程图、操作截图的占位说明
    - 文档更新维护说明
```
---

## 开发执行建议
1.  **严格按阶段顺序开发**：每个阶段完成后必须进行完整的测试，确保功能正常后再进入下一阶段，避免后续功能依赖的基础模块出现问题
2.  **代码版本管理**：使用Git管理代码，每个阶段完成后提交一个版本，方便回滚与迭代
3.  **AI生成代码后必须校验**：AI生成的代码需要手动检查逻辑、安全漏洞、兼容性，测试通过后再合并到主分支
4.  **逐步迭代功能**：先完成核心的靶场功能，再开发SOC功能，先保证基础流程跑通，再优化细节与体验
5.  **持续安全测试**：每个功能开发完成后，都要进行安全测试，避免出现越权、注入、容器逃逸等高危漏洞