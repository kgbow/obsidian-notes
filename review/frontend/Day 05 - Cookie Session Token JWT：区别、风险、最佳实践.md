---
day: 5
track: frontend
status: todo
source: "[[review/summary.md]]"
title: "Cookie Session Token JWT：区别、风险、最佳实践"
---

# Cookie / Session / Token / JWT：区别、风险、最佳实践

## 30 秒回答
Cookie 是浏览器自动随请求携带的一段小数据；Session 是服务端保存的会话状态，通常用 Cookie（`session_id`）来关联；Token 是客户端保存的凭证字符串（常放 `Authorization: Bearer`），服务端可无状态验证；JWT 是一种 Token 格式（header.payload.signature），可自包含用户信息并用签名防篡改。安全上：Cookie 易受 CSRF（因为自动携带），Token 放 Web 存储易受 XSS（因为可读），实际常用“短期 access token + 长期 refresh token + HttpOnly Cookie/旋转刷新”组合。

## 区别（按“存哪里/谁来带/是否无状态”记）
- Cookie：客户端存，浏览器自动带；适合会话标识、偏好；大小/域限制明显。
- Session：服务端存状态；优点易失效/可控，缺点需要存储与集群共享（Redis/Sticky）。
- Token：通常客户端保存并手动放请求头；适合 API/跨端；更容易做无状态。
- JWT：Token 的一种；优点自包含、验证快；缺点体积大、泄露即有风险，吊销难（需黑名单/短过期）。

## 风险点（面试会追的）
- XSS：一旦脚本注入，能读到 `localStorage/sessionStorage` 的 token。
- CSRF：cookie 自动携带导致“跨站写”；SameSite/Lax/Strict 能显著缓解。
- JWT 过期与刷新：access token 短过期；refresh token 需要更严格保护与轮换。
- “注销/踢下线”怎么做：Session 直接删；JWT 需要黑名单/版本号/短过期 + 刷新轮换。

## 推荐实践（偏工程落地）
- Cookie：`HttpOnly`（防 XSS 读取）、`Secure`（仅 HTTPS）、`SameSite=Lax/Strict`（防 CSRF）、合理 `Domain/Path`、短 `Max-Age`。
- Token：access token 放内存（减少持久化暴露面），刷新用 HttpOnly cookie 或安全存储；配合 CSP、输入输出转义、依赖安全扫描降低 XSS。
- JWT：payload 别放敏感信息；`exp` 要短；服务端校验 `iss/aud`；必要时做 token 版本号或黑名单。

## 常见追问（准备一句话答案）
- “为什么 Cookie 会有 CSRF 风险，而 Bearer Token 相对小？”（Cookie 自动带；Token 需要 JS 主动加，第三方站拿不到）
- “既要防 CSRF 又要防 XSS，怎么取舍？”（前端最难的是 XSS；优先把 token 保护在 HttpOnly cookie/内存，并用 SameSite/CSRF token）
- “refresh token 泄露怎么办？”（轮换 refresh token、绑定设备/指纹、异常检测、服务端撤销）
