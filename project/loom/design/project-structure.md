
选型（**Gin + Zap + Viper + Postgres + sqlx；Vue3 + Tailwind，可选 shadcn-vue；邮箱登录 + JWT**）给你一套**“企业级通用地基”**：目录结构、约定规范、核心模块拆分、最小用户系统（可跑通注册/登录/鉴权/刷新）、以及前后端如何衔接。你后续加业务（笔记/问答/附件）基本只是在既有骨架里加 module。

  

---

  

# 1) Monorepo 结构（推荐最终版）

  

```

repo/

  apps/

    server/

      cmd/

        server/

          main.go

      internal/

        bootstrap/          # 依赖装配(配置/日志/DB/路由)

        config/             # viper配置加载/校验

        log/                # zap封装

        api/

          http/

            router.go       # 路由注册

            middleware/     # jwt、requestid、recover、cors

            handler/        # handler(薄)

            dto/            # 请求响应结构体

            response/       # 统一返回格式

        domain/

          user/             # 领域模型与接口

        service/

          user/             # 用例层：注册/登录/刷新

        repo/

          db/

            user_repo.go    # sqlx实现

            tx.go           # 事务封装(可选)

        auth/

          jwt/              # jwt签发/校验/claims

          password/         # bcrypt封装

        validator/          # 参数校验（go-playground/validator）

        errors/             # 统一错误码与映射

        clock/              # 时间抽象(测试用)

      migrations/

      tests/

        integration/

      go.mod

      Dockerfile

    web/

      src/

        app/

          main.ts

          router/

          providers/        # query/pinia/theme等

        pages/

          auth/

          dashboard/

        shared/

          api/              # fetch/axios封装、token存取

          ui/               # 基础组件 + 可选shadcn-vue封装层

          lib/              # 工具/校验

          styles/

          config/

        entities/

          user/

        features/

          auth/             # 登录注册、守卫、token刷新

        widgets/

          layout/           # AppShell、Sidebar、Topbar

      vite.config.ts

      Dockerfile

  deploy/

    docker-compose.yml

  scripts/

  docs/

  Makefile

  .github/workflows/

  .env.example

  README.md

```

  

> 这套结构的关键：**api/handler 薄、service 承担用例、repo(sqlx) 隔离存储、auth 独立**。业务扩展就是加 domain/service/repo/handler 四件套。

  

---

  

# 2) 后端地基（Gin + Zap + Viper + sqlx）

  

## 2.1 配置（viper）约定

  

* 只认环境变量 + `.env`（开发）

* 强类型配置结构体，启动时校验必填项

* 敏感字段脱敏打印摘要

  

**建议配置项：**

  

* `APP_ENV=dev|prod`

* `HTTP_ADDR=:8080`

* `CORS_ORIGINS=http://localhost:5173`

* `DB_DSN=postgres://...`

* JWT：

  

  * `JWT_ISSUER=notes`

  * `JWT_ACCESS_TTL=15m`

  * `JWT_REFRESH_TTL=30d`

  * `JWT_SIGNING_KEY=...`（HS256）

* `PASSWORD_BCRYPT_COST=12`

  

---

  

## 2.2 日志（zap）约定

  

* 结构化 JSON 日志（prod）

* dev 可用 console encoder

* 每个请求必须带 `request_id`

  

**日志字段建议：**

  

* `request_id, method, path, status, latency_ms, user_id(optional), ip`

  

---

  

## 2.3 HTTP 中间件（必备清单）

  

* `RequestID`：生成/透传 `X-Request-Id`

* `AccessLog`：请求日志（状态码 + 耗时）

* `Recovery`：panic 兜底 + stack

* `CORS`：从配置读取 origins

* `AuthJWT`：解析 Authorization Bearer token，注入 `ctx.user`

  

---

  

## 2.4 统一响应与错误模型（企业级关键）

  

**成功：**

  

```json

{ "data": ..., "request_id": "..." }

```

  

**失败：**

  

```json

{

  "error": {

    "code": "UNAUTHORIZED",

    "message": "invalid token",

    "request_id": "...",

    "details": {}

  }

}

```

  

### 统一错误码建议（够用且通用）

  

* `INVALID_ARGUMENT`（400）

* `UNAUTHORIZED`（401）

* `FORBIDDEN`（403）

* `NOT_FOUND`（404）

* `CONFLICT`（409，如邮箱已注册）

* `INTERNAL`（500）

  

后端内部：service/repo 返回自定义错误（带 code），handler 只负责映射 HTTP 状态。

  

---

  

## 2.5 DB（Postgres + sqlx）约定

  

* `sqlx.DB` 单例连接池

* 所有 repo 方法签名都带 `context.Context`

* 统一超时（可在中间件注入 request deadline）

* 事务封装预留：`WithTx(ctx, func(tx *sqlx.Tx) error)`

  

---

  

# 3) 用户系统（邮箱唯一标识 + JWT）

  

## 3.1 认证策略（推荐）

  

* **Access Token**：短期（15m），放 `Authorization: Bearer <token>`

* **Refresh Token**：长期（30d），建议放 **HttpOnly Cookie**（更安全）

  

  * 如果你更想简单也可以返回给前端存 localStorage，但安全性差些

* 支持 `POST /auth/refresh` 刷新 access（和可选 rotation）

  

> 自托管也建议用 Cookie Refresh，体验好且安全。

  

---

  

## 3.2 最小表结构（migrations）

  

`users`

  

* `id` (uuid, pk)

* `email` (citext or varchar + lower unique)

* `password_hash` (varchar)

* `created_at`, `updated_at`

* `last_login_at` (nullable)

  

`refresh_tokens`（推荐，支持注销/多设备/吊销）

  

* `id` (uuid pk)

* `user_id` (fk)

* `token_hash` (varchar)  # refresh token 做哈希存储，避免明文泄露

* `expires_at`

* `revoked_at` (nullable)

* `created_at`

* `user_agent` / `ip`（可选）

  

**索引：**

  

* users(email unique)

* refresh_tokens(user_id, expires_at)

* refresh_tokens(token_hash unique)

  

---

  

## 3.3 API 契约（后端先把这些打通）

  

### Auth

  

* `POST /api/auth/register`

  

  * body: `{ email, password }`

  * return: `{ user, access_token }` + set refresh cookie

* `POST /api/auth/login`

  

  * body: `{ email, password }`

  * return: `{ user, access_token }` + set refresh cookie

* `POST /api/auth/logout`

  

  * 清 refresh cookie + 吊销当前 refresh token

* `POST /api/auth/refresh`

  

  * 用 cookie refresh 置换 access（可 rotation）

* `GET /api/auth/me`（需要 JWT）

  

  * 返回当前用户信息

  

### Health

  

* `GET /api/health`（存活）

* `GET /api/ready`（DB ping）

  

---

  

## 3.4 JWT Claims 约定

  

* `sub = user_id`

* `email`

* `iss = JWT_ISSUER`

* `iat/exp`

* 可加 `jti`（方便追踪与吊销策略）

  

---

  

## 3.5 密码存储

  

* bcrypt（cost=12 起）

* 注册/登录做基础防爆破（后面再加 rate limit）

  

---

  

# 4) 前端地基（Vue3 + TS + Tailwind，可选 shadcn-vue）

  

## 4.1 前端基础栈建议

  

* Vue3

* Vue Router

* Vue Composition API

* Pinia：只存 UI 状态 + auth 状态（少量）

* TanStack Vue Query：请求缓存/刷新（推荐，但你也可以先不用）

* Tailwind：作为基础样式系统

* 可选：shadcn-vue

* i18n

* pnpm作为包管理

* eslint + prettier + typecheck

  

  * 建议做一层 `shared/ui` 封装，未来要换库不痛

  

---

  

## 4.2 前端 Auth 方案（与后端对齐）

  

### Token 存储（推荐组合）

  

* Access Token：内存 +（可选）sessionStorage（页面刷新可恢复）

* Refresh Token：HttpOnly Cookie（前端不可见）

* API 请求：

  

  * 每次请求带 `Authorization: Bearer <access>`

  * access 过期：自动调用 `/auth/refresh` 获取新 access，再重放原请求

  

### 路由守卫

  

* `meta.requiresAuth = true`

* 进入受保护页面：

  

  1. 若有 access：放行

  2. 若无 access：先尝试 refresh

  3. refresh 失败：跳转 `/login`

  

---

  

## 4.3 页面骨架（先不做业务也需要）

  

* `/login` 登录页

* `/register` 注册页

* `/` 受保护的 AppShell（以后 dashboard 就挂这里）

* `/settings`（先占位）

* `NotFound` / `Error` 页

  

---

  

## 4.4 API Client 封装（企业级必须统一）

  

建议在 `shared/api` 封装一个 client：

  

* baseURL：`/api`

* 请求拦截：自动加 Authorization

* 响应拦截：

  

  * 401 且可刷新：走 refresh → 重试

  * 统一把后端 `{error:{...}}` 映射成前端 `ApiError` 类

* request_id：开发环境打印到 console（排障极快）

  

---

  

## 4.5 UI 基建（Tailwind + 可选 shadcn-vue）

  

建议你把 UI 分两层：

  

* `shared/ui/base`：Button/Input/Dialog/Toast（完全可控）

* `shared/ui/shadcn`：如果启用 shadcn-vue，用它来实现 base 的内部

  

这样你可以：

  

* 默认纯 Tailwind

* 需要高级组件时切到 shadcn-vue，不影响业务层代码

  

---

  

# 5) 统一工程规范（必须从第一天就上）

  

## 5.1 代码质量

  

* Go：gofmt + goimports + golangci-lint

* Web：eslint + prettier + typecheck

* 提交：Conventional Commits（commitlint + hooks）

  

## 5.2 分层约束（写进 docs/README）

  

* handler 不写业务逻辑

* service 不直接写 SQL

* repo 不返回未包装的底层错误（要转换为 domain error / internal error）

  

---

  

# 6) 部署与本地开发（docker-compose + Makefile）

  

## 6.1 docker-compose（dev）

  

* postgres（固定版本）

* server（可选 air 热重载）

* web（vite dev server）

  

## 6.2 生产部署建议（简化）

  

* 前端 `vite build` 输出静态文件

* Go server 同时：

  

  * 提供 `/api/*`

  * 托管 `/` 静态资源（部署最简单）

  

---

  

# 7) 最小“地基验收标准”（不涉及业务）

  

你搭完后，必须做到下面这些都通：

  

1. `make dev` 一键起：postgres + server + web

2. 打开前端：

  

   * 注册 → 登录 → 进入受保护页面

3. 刷新页面仍能保持登录（靠 refresh cookie 自动 refresh）

4. 后端日志里每个请求都有 `request_id` + 耗时

5. `/api/ready` 会检查 DB 连接

6. `golangci-lint` + `eslint` 都能跑通