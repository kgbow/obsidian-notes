---
day: 23
track: frontend
status: todo
source: "[[review/summary.md]]"
title: "React Hooks 常见坑（依赖数组、闭包、useMemo useCallback）"
---


# React Hooks 常见坑（依赖数组、闭包、useMemo useCallback）

## 30 秒回答
Hooks 的坑主要来自闭包与依赖：effect 里读到的是某次渲染的快照；依赖缺失会用旧值，依赖过多会频繁执行。useMemo/useCallback 是优化工具，先定位瓶颈再用。

## 核心点
- 依赖数组：用到了什么就依赖什么（或改写为函数式更新/refs）
- 闭包陷阱：定时器/事件回调读旧 state
- 竞态：请求返回顺序不确定，需要取消或丢弃旧响应

## 追问（八股 + 深挖）
- useEffect vs useLayoutEffect？
- 为什么“只跑一次”的 effect 可能是 bug？
- useMemo/useCallback 什么时候能真正省时间？

## 落地/实践
- 异步请求用 AbortController 或 requestId 丢弃过期响应
- 事件回调用 setState(prev=>...) 或 useRef 保存最新值
- 开启 eslint-plugin-react-hooks，减少漏依赖

## 常见坑
- 为了消除依赖警告随意禁用规则
- 滥用 useMemo/useCallback 增加复杂度却无收益
