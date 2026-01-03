---
day: 27
track: backend
status: todo
source: "[[review/summary.md]]"
title: "分布式锁正确姿势（续租 误删 超时 Redlock 争议点）"
---


# 分布式锁正确姿势（续租 误删 超时 Redlock 争议点）

## 30 秒回答
Redis 分布式锁常用：SET key value NX PX（带唯一 value），解锁用 Lua 校验 value 再 DEL 防误删。要处理超时、续租与锁过期导致并发执行风险；Redlock 有争议，面试能说明故障模型与取舍即可。

## 核心点
- 加锁：SET NX PX + 唯一 value
- 解锁：Lua 校验 value
- 续租：watchdog（谨慎）
- 超时：临界区要短或可续租

## 追问（八股 + 深挖）
- 为什么必须校验 value？（防误删）
- 锁过期但业务没完怎么办？
- Redlock 争议点是什么？

## 落地/实践
- 临界区尽量短；必要时用续租 + 兜底补偿
- 把幂等/去重作为基础能力减少锁需求

## 常见坑
- 把锁当万能（吞吐下降/死锁风险）
- 无校验解锁导致误删他人锁
