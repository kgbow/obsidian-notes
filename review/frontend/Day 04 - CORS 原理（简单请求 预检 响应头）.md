---
day: 4
track: frontend
status: todo
source: "[[review/summary.md]]"
title: "CORS 原理（简单请求 预检 响应头）"
---

# CORS 原理（简单请求/预检/响应头）

## 🎯 核心概念（30 秒回答）

> **同源策略**限制"跨源读响应"，**CORS** 是服务器通过响应头告诉浏览器"这个跨源允许访问"。

**关键流程：**
1. 满足条件 → **简单请求**（不发预检，直接请求）
2. 不满足条件 → **预检请求**（先 OPTIONS，服务器同意后发真正请求）
3. ⚠️ **CORS 只发生在浏览器**（服务端到服务端不受限）

---

## 🔍 什么是"跨源"

`协议/域名/端口` **任一不同**即跨源：

```
✅ 同源：https://example.com:443/api
❌ 跨源：http://example.com/api        （协议不同）
❌ 跨源：https://api.example.com/api  （域名不同）
❌ 跨源：https://example.com:8080/api （端口不同）
```

---

## 📋 简单请求（不预检）

**必须同时满足：**
- **方法：** `GET` / `POST` / `HEAD`
- **Content-Type：** 仅限 3 种
  - `application/x-www-form-urlencoded`
  - `multipart/form-data`
  - `text/plain`
- **请求头：** 不包含"非简单头"（如 `X-Token`、自定义头等）

> 💡 **面试陷阱：** `application/json` 不是简单请求的 Content-Type！

---

## ✈️ 预检请求（Preflight）

### 请求示例
```http
OPTIONS /api/data HTTP/1.1
Origin: https://a.com
Access-Control-Request-Method: PUT
Access-Control-Request-Headers: authorization,x-token
```

### 响应示例（必须包含）
```http
HTTP/1.1 204 No Content
Access-Control-Allow-Origin: https://a.com
Access-Control-Allow-Methods: GET,POST,PUT,DELETE
Access-Control-Allow-Headers: authorization,x-token
Access-Control-Max-Age: 600
```

| 响应头 | 作用 |
|--------|------|
| `Access-Control-Allow-Origin` | 允许的源（`*` 或具体域名） |
| `Access-Control-Allow-Methods` | 允许的 HTTP 方法 |
| `Access-Control-Allow-Headers` | 允许的请求头 |
| `Access-Control-Max-Age` | 预检结果缓存时间（秒） |

---

## 🍪 带 Cookie 的跨源（Credentials）

**前端配置：**
```js
fetch(url, { credentials: "include" })
```

**服务端响应头：**
```http
Access-Control-Allow-Credentials: true
Access-Control-Allow-Origin: https://a.com  ⚠️ 不能是 *
Vary: Origin  ⚠️ 防止 CDN 缓存串源
```

> ⚠️ **三原则：** Credentials + 具体 Origin + Vary: Origin

---

## 🎭 实际请求响应头

**简单/非简单请求的真正请求都需要：**
```http
Access-Control-Allow-Origin: https://a.com
Access-Control-Expose-Headers: x-custom-header  ⚠️ 允许前端读取的响应头
```

> 💡 默认只能读取 6 个简单响应头，其他需 `Expose-Headers` 声明

---

## ❓ 常见追问

### Q: 为什么 Postman 能跨域，浏览器不行？
**A:** 同源策略是 **浏览器安全模型**，Postman/curl 等工具不受限。

### Q: CORS 能防 CSRF 吗？
**A:** **不能。**
- CORS 限制"跨站读响应"
- CSRF 是"跨站写请求"（浏览器自动带 Cookie）
- 防范 CSRF 需要_csrf token_、_SameSite Cookie_ 等

### Q: 预检为什么变慢？如何优化？
**原因：** 每次非简单请求前都发 OPTIONS
**优化：**
1. 减少自定义请求头 / 非简单 Content-Type
2. 设置 `Access-Control-Max-Age` 缓存预检结果
3. 尽量使用简单请求

### Q: `Access-Control-Allow-Origin: *` 有什么风险？
**A:**
1. 配合 `credentials` 会被浏览器直接拒绝
2. 放开所有源的读权限（敏感数据泄露）
3. 生产环境应使用**白名单域名**

---

## 🔥 面试高频考点

1. ✅ **简单请求的 3 个条件**（尤其是 Content-Type）
2. ✅ **预检请求的请求/响应头**
3. ✅ **带 Cookie 的三原则**
4. ✅ **CORS ≠ CSRF 防护**
5. ✅ **跨域 vs 跨源**（本质相同，表述不同）
