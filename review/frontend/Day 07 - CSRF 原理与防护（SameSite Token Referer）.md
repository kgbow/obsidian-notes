---
day: 7
track: frontend
status: todo
source: "[[review/summary.md]]"
title: "CSRF 原理与防护（SameSite Token Referer）"
---


# CSRF 原理与防护（SameSite Token Referer）

## 30 秒回答
CSRF 利用浏览器自动携带 Cookie，让用户在已登录态下发起非预期写操作。组合防护：SameSite + CSRF Token + 校验 Origin/Referer + 关键操作二次确认。

## 核心点
- CSRF 是跨站写，和 CORS 不是一回事
- SameSite=Lax 默认已能挡住大量场景
- Token 防护要服务端校验且与 session/用户绑定

## 追问（八股 + 深挖）
- 为什么 Bearer Token 相对不易 CSRF？
- SameSite=Lax 对第三方登录有什么影响？
- GET 也能 CSRF 吗？（如果你用 GET 做写）

## 落地/实践
- 写接口统一要求 JSON + token
- 服务端中间件校验 Origin/Token
- 敏感操作加一次性 token/验证码/二次确认

## 常见坑
- 把 CORS 当 CSRF 防护
- 写接口用 GET 或无 token 校验
