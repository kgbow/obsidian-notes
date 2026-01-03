---
day: 4
track: backend
status: todo
source: "[[review/summary.md]]"
title: "select 用法与公平性、default 的坑"
---

# Go select（用法/公平性/default 坑）

## 30 秒回答
`select` 用于同时等待多个 channel 操作（收/发）。当多个 case 同时就绪时，Go 会伪随机选择一个，避免长期偏向某个 case（“相对公平”，但不提供严格公平保证）。加了 `default` 会让 `select` 变成非阻塞：如果没有任何 case 就绪就立即执行 `default`，最容易写出忙等（busy loop）导致 CPU 100%。

## 典型用法（面试常写）
- 多路复用：同时等多个输入
- 超时：`select { case <-ch: ...; case <-time.After(d): ... }`
- 取消：`select { case <-ctx.Done(): ... }`

## default 的坑（高频）
- 忙等：
```go
for {\n  select {\n  case v := <-ch:\n    _ = v\n  default:\n    // 这里如果什么都不做，会疯狂空转\n  }\n}\n```
解决：不要 default；或在 default 里 `time.Sleep`；更推荐用阻塞 select + 退出条件（ctx/ticker）。

## time.After 的坑（进阶加分）
- 在循环里频繁 `time.After` 会分配很多计时器，可能带来 GC 压力
- 解决：复用 `time.NewTimer` / `time.NewTicker`，用完 `Stop` 并 drain

## 面试常见追问
- `select {}` 是什么？（永远阻塞）
- nil channel 在 select 里什么效果？（该 case 永远不会就绪，可用来动态启用/禁用 case）
- “公平性”能保证吗？（不保证严格公平，只是随机选择避免饥饿）
