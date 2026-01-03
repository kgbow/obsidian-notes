---
day: 11
track: backend
status: todo
source: "[[review/summary.md]]"
title: "error 最佳实践（wrap、errors.Is As、sentinel）"
---


# error 最佳实践（wrap、errors.Is As、sentinel）

## 30 秒回答
按“定义-机制-场景-边界”回答：一句话结论 + 核心流程 + trade-off + 一个落地案例（指标/验证）。

## 核心点
- 一句话定义
- 核心机制/流程（2-3 点）
- 边界条件与 trade-off

## 追问（八股 + 深挖）
- 它解决什么问题？代价是什么？
- 与相似方案怎么对比？
- 线上如何定位验证？

## 落地/实践
- 给一个项目场景（缓存/DB/并发）
- 说明监控/压测/回归方法

## 常见坑
- 只背概念不讲落地
- 没有证据链
