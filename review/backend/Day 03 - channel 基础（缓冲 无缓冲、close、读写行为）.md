---
day: 3
track: backend
status: todo
source: "[[review/summary.md]]"
title: "channel 基础（缓冲 无缓冲、close、读写行为）"
---

# Go channel 基础（缓冲/无缓冲、close、读写语义）

## 30 秒回答
channel 用于 goroutine 间通信与同步。无缓冲 channel（`make(chan T)`）发送和接收必须“同时到场”，因此天然同步；有缓冲 channel（`make(chan T, n)`）在缓冲未满时发送不阻塞、缓冲为空时接收阻塞。关闭 channel 用于广播“不会再有数据”；从已关闭且已读空的 channel 接收会立即返回零值并且 `ok=false`；向已关闭的 channel 发送会 panic。

## 缓冲 vs 无缓冲（怎么选）
- 无缓冲：更像“交接点”（同步），适合需要严格的节奏/背压
- 有缓冲：更像“队列”（异步），适合削峰、解耦生产消费速度

## close 的语义（高频）
- `close(ch)` 表示“不会再发送”，不是“清空数据”
- 接收端：
  - `v, ok := <-ch`：若 channel 关闭且已空，则 `ok=false`
  - `for v := range ch`：会一直读到关闭且 drain 完成
- 发送端：
  - `close` 只能由“发送方/拥有者”做（约定），避免多方 close 造成 panic

## 常见坑
- 关闭后再发送：panic
- 多个 goroutine 都 `close(ch)`：竞态 + panic
- 忘记关闭导致 `range ch` 永远阻塞
- 读 nil channel / 写 nil channel：永久阻塞（可用于 select 开关，但要小心）

## 面试常见追问
- 为什么建议“让发送方关闭”？（发送方最清楚何时不再发送，避免多方 close）
- channel 能当锁用吗？（可以用 1 缓冲实现 semaphore，但可读性/性能上往往用 `Mutex` 更合适）
- 如何实现 worker pool/优雅退出？（用 `context` + close 工作队列 + `WaitGroup`）

## 小例子（关闭与 ok）
```go
ch := make(chan int, 1)\nch <- 1\nclose(ch)\n\nv1, ok1 := <-ch // v1=1 ok1=true\nv2, ok2 := <-ch // v2=0 ok2=false（已关闭且为空）\n```
