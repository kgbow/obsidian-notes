---
day: 51
track: frontend
status: todo
source: "[[review/summary.md]]"
title: "前端面试手写题：实现 EventEmitter（on off once emit）"
---


# 前端面试手写题：实现 EventEmitter（on off once emit）

## 30 秒回答
手写题建议：先说清 API 与边界，再写最小可运行版本，最后补 corner cases（取消/错误/并发/顺序）并说明复杂度。

## 核心点
- 先写数据结构/状态变量
- 补输入输出与边界
- 说明时间/空间复杂度

## 追问（八股 + 深挖）
- 如何支持取消？
- 如何处理异常？
- 如何保证顺序/并发安全？

## 落地/实践
- 先通过最小功能，再迭代增强（cancel/timeout）
- 配合单测验证

## 常见坑
- 上来就写大段代码不讲边界
- 遗漏错误处理/取消机制
