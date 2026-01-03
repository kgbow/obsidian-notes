---
day: 36
track: backend
status: todo
source: "[[review/summary.md]]"
title: "pprof 怎么用？CPU 内存 阻塞分析思路"
---


# pprof 怎么用？CPU 内存 阻塞分析思路

## 30 秒回答
pprof 用于性能剖析：CPU 看热点调用栈，heap 看分配/存活，block/mutex 看阻塞与锁竞争。流程：先用指标确认问题，再抓 profile，对比前后版本验证优化。

## 核心点
- CPU：profile 采样 30s 找热点
- heap：allocs vs inuse 区分分配/存活
- mutex/block：分析锁竞争/阻塞

## 追问（八股 + 深挖）
- 如何避免采样影响线上？（低频/灰度）
- 怎么看火焰图/累计时间？
- 优化如何验证无回归？

## 落地/实践
- 把 /debug/pprof 挂在内网或加鉴权
- 用压测/灰度对比前后 profile

## 常见坑
- 没证据就“拍脑袋优化”
- 只看 top 不看调用路径导致误判
