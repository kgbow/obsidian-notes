---
day: 2
track: backend
status: todo
source: "[[review/summary.md]]"
title: "map 底层与特性（无序、扩容、并发不安全原因）"
---

# Go map 底层与特性（无序/扩容/并发）

## 30 秒回答
Go 的 `map` 是哈希表实现，底层由 bucket（桶）数组组成，key 经过哈希后定位到桶，再在桶里线性查找。map 遍历是无序且“刻意随机化”的。扩容时会渐进式迁移桶（避免一次性长暂停）。map 的并发读写不安全：并发写、或读写同时发生可能触发竞态甚至运行时崩溃，需要 `sync.Mutex`/`sync.RWMutex` 或 `sync.Map` 保护。

## 核心特性
- 无序：遍历顺序不稳定（语言/运行时刻意打散，避免依赖顺序与安全问题）
- 扩容：当负载因子过高/溢出桶过多会触发 grow；搬迁是渐进进行的
- 删除：`delete(m, k)` 不会立刻缩容；缩容策略由运行时决定（通常不主动缩小）

## 并发不安全原因（怎么讲更准确）
- 写操作会改动桶结构/溢出链/迁移状态；读操作可能看到“中间态”
- 运行时会检测到并发写（以及某些读写组合）并 panic：`fatal error: concurrent map writes`

## 解决方案（面试建议按场景答）
- 读多写少、简单：`sync.RWMutex + map`
- 高并发、键分散：分片 map（多个 map + 多把锁）
- 某些读多写少且键稳定：`sync.Map`（适合特定模式：大量读、少量写、key 生命周期长）

## 面试常见追问
- map 查找/插入复杂度？（平均 O(1)，极端哈希冲突退化）
- key 能用哪些类型？（可比较：`==`/`!=`，如 string/int/指针/数组/struct（字段需可比较）；slice/map/function 不行）
- 取不存在的 key 会怎样？（返回零值；可用 `v, ok := m[k]`）
- 为什么遍历顺序每次不一样？（不保证顺序，运行时随机化）

## 小例子（正确的并发写法）
```go
var (\n  mu sync.RWMutex\n  m = map[string]int{}\n)\n\nmu.Lock()\nm[\"a\"]++\nmu.Unlock()\n```
