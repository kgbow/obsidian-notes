---
day: 4
track: frontend
status: todo
source: "[[review/summary.md]]"
title: "CORS 原理（简单请求 预检 响应头）"
---

# CORS 原理（简单请求/预检/响应头）

## 30 秒回答
浏览器同源策略会限制“跨源读响应”。CORS 是服务器通过响应头告诉浏览器“这个跨源是允许的”。满足条件的跨源请求是“简单请求”，不会发预检；否则浏览器会先发一个 `OPTIONS` 预检请求，服务器同意后浏览器才会发真正请求。关键点是：CORS 只发生在浏览器，服务端到服务端不受同源策略限制。

## 什么是“跨源”
只要 `协议/域名/端口` 任一不同就是跨源。

## 简单请求（满足才不预检）
常见口径：
- 方法是 `GET/POST/HEAD`
- `Content-Type` 仅限 `application/x-www-form-urlencoded`、`multipart/form-data`、`text/plain`
- 不包含“非简单请求头”（例如自定义 `X-Token`、某些 `Authorization` 等）

## 预检请求（Preflight）
浏览器先发：
- `OPTIONS /path`
- `Origin: https://a.com`
- `Access-Control-Request-Method: PUT`
- `Access-Control-Request-Headers: authorization,x-token`

服务器需要在响应里返回：
- `Access-Control-Allow-Origin: https://a.com`（或 `*`）
- `Access-Control-Allow-Methods: GET,POST,PUT,...`
- `Access-Control-Allow-Headers: authorization,x-token`
- `Access-Control-Max-Age: 600`（缓存预检结果）

## 带 Cookie 的跨源（credentials）
- 前端：`fetch(url, { credentials: "include" })`
- 服务端：`Access-Control-Allow-Credentials: true`
- 且 `Access-Control-Allow-Origin` 不能是 `*`，必须回显具体 Origin
- 建议加 `Vary: Origin`，避免 CDN/代理缓存串源

## 常见追问
- 为什么 Postman 能跨域，浏览器不行？（同源策略是浏览器安全模型）
- CORS 能防 CSRF 吗？（不能；CSRF 是“跨站写”，CORS 主要限制“跨站读”）
- 预检为什么会变慢？怎么优化？（减少自定义头/非简单 content-type；设置 `Access-Control-Max-Age`）
- `Access-Control-Allow-Origin: *` 有啥风险？（配合 credentials 会被浏览器拒绝；同时放开读权限）
