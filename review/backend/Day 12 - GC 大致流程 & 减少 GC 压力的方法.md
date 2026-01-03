---
day: 12
track: backend
status: todo
source: "[[review/summary.md]]"
title: "GC 大致流程 & 减少 GC 压力的方法"
---


# GC 大致流程 & 减少 GC 压力的方法

## 30 秒回答
Go GC 是并发标记-清扫，尽量降低 STW。降低 GC 压力核心：减少分配、降低对象存活时间、复用内存。

## 核心点
- 预分配 slice/map
- 减少临时对象
- sync.Pool 复用短生命周期对象
- 减少指针数量降低扫描成本

## 追问（八股 + 深挖）
- 写屏障是什么？
- 怎么观测 GC？（gctrace/pprof）
- 为什么堆分配多会慢？

## 落地/实践
- pprof heap/allocs 找热点分配
- 热点路径减少临时对象/复用 buffer

## 常见坑
- 不 profile 直接“优化 GC”
- 滥用 sync.Pool 导致复杂度上升
