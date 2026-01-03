---
day: 21
track: frontend
status: todo
source: "[[review/summary.md]]"
title: "前端安全综合：XSS CSRF Clickjacking Token 存哪"
---


# 前端安全综合：XSS CSRF Clickjacking Token 存哪

## 30 秒回答
XSS 是把恶意脚本注入页面并在用户浏览器执行，目标是窃取凭证、冒充操作或篡改页面。防护主线：输出编码（按上下文）+ CSP + 减少危险 DOM API + HttpOnly/Secure Cookie。

## 核心点
- 类型：反射型/存储型/DOM 型
- 危险点：innerHTML/拼 URL/事件属性/不可信富文本
- CSP：用 nonce/hash 收紧 script-src，逐步禁用 inline/eval
- 凭证：敏感 Cookie 用 HttpOnly + Secure + SameSite

## 追问（八股 + 深挖）
- HttpOnly 能防什么/不能防什么？
- CSP Report-Only 怎么灰度？
- 富文本/Markdown 如何安全渲染？

## 落地/实践
- 封装安全渲染组件，禁用 innerHTML 直写
- 先上 CSP Report-Only，上报后再收紧
- 依赖治理（SCA）+ 禁止未知第三方脚本

## 常见坑
- 把“过滤输入”当万能（应做输出编码）
- 只讲概念不讲落地（CSP/模板/规范）
