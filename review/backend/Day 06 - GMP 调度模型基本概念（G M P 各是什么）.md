---
day: 6
track: backend
status: todo
source: "[[review/summary.md]]"
title: "GMP 调度模型基本概念（G M P 各是什么）"
---


# GMP 调度模型基本概念（G M P 各是什么）

## 30 秒回答
GMP：G 是 goroutine，M 是 OS 线程，P 是调度上下文（运行队列）。调度器把可运行 G 分配到拥有 P 的 M 上，通过本地队列/全局队列/work stealing 平衡负载。

## 核心点
- G/M/P 职责与关系
- GOMAXPROCS 决定 P 数（并行度）
- 阻塞 syscall 时 P 可让给其他 M

## 追问（八股 + 深挖）
- work stealing 怎么做？
- GOMAXPROCS 改变什么？
- 怎么观测调度开销？（trace/pprof）

## 落地/实践
- 关注阻塞点（锁/I-O）与 goroutine 数量趋势
- pprof goroutine 聚类定位泄漏/阻塞

## 常见坑
- 把 goroutine 数量当并行度
- 无超时导致 goroutine 堵住
