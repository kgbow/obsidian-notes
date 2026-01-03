---
day: 5
track: backend
status: todo
source: "[[review/summary.md]]"
title: "context 使用场景（超时 取消 传值规范）"
---

# Go context（超时/取消/传值规范）

## 30 秒回答
`context.Context` 用来在请求链路中传递“取消信号、截止时间（deadline）、以及少量请求级别元数据”。典型场景是 HTTP/RPC 请求：上游超时或客户端断开时，通过 `ctx.Done()` 通知下游 goroutine/数据库调用尽快退出。`WithCancel/WithTimeout/WithDeadline` 会返回一个 `cancel()`，需要及时调用释放资源；`WithValue` 只用于跨 API 边界传递 request-scoped 的元数据（trace-id 等），不要当作业务参数容器。

## 常用 API
- `context.Background()`：根 context（main/初始化）
- `context.TODO()`：占位（还没想好用哪个）
- `context.WithCancel(parent)`：手动取消
- `context.WithTimeout(parent, d)` / `WithDeadline`：超时/截止时间
- `context.WithValue(parent, key, val)`：传值（谨慎）

## 规范（面试回答加分项）
- `ctx` 一般作为函数第一个参数：`func Do(ctx context.Context, ...)`
- 不要传 `nil` ctx（用 `context.Background()`）
- `WithTimeout/WithCancel` 一定 `defer cancel()`，避免泄露 timer/资源
- `WithValue`：key 用自定义类型避免冲突；只放少量、不可或缺的请求元数据（trace/user id）

## 常见坑
- 忘记 `cancel()`：导致计时器/子 context 不能及时释放（尤其循环/高并发下明显）
- 在 ctx 里塞“大对象/业务参数”：可读性差、难排查、易误用
- 下游不检查 `ctx.Done()`：取消信号传不到尽头，仍然做无效工作

## 面试常见追问
- 取消是怎么传播的？（树状结构：parent cancel → child 收到 Done）
- deadline 到了会发生什么？（`ctx.Done()` 关闭，`ctx.Err()` 返回 `DeadlineExceeded`）
- 数据库/HTTP 调用怎么和 ctx 配合？（用带 ctx 的 API：`http.NewRequestWithContext`、`db.QueryContext`）

## 小例子（超时 + defer cancel）
```go
ctx, cancel := context.WithTimeout(context.Background(), 200*time.Millisecond)\ndefer cancel()\n\nreq, _ := http.NewRequestWithContext(ctx, \"GET\", url, nil)\nresp, err := http.DefaultClient.Do(req)\n_ = resp\n_ = err\n```
