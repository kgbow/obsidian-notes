---
day: 33
track: frontend
status: todo
source: "[[review/summary.md]]"
title: "微前端是什么？常见实现（qiankun Module Federation）"
---


# 微前端是什么？常见实现（qiankun Module Federation）

## 30 秒回答
微前端把大应用拆成可独立开发/部署的子应用，适合多团队协作与技术迁移。实现有基座路由加载（qiankun/single-spa）、构建时模块联邦（Module Federation）等。落地关键是隔离、通信、性能与治理。

## 核心点
- 隔离：CSS/JS 作用域、全局污染、运行时沙箱
- 通信：事件总线/共享 store/postMessage
- 性能：共享依赖、预加载、首屏拆分
- 治理：版本、灰度、监控、降级与回滚

## 追问（八股 + 深挖）
- 为什么小项目不适合微前端？（成本>收益）
- 共享依赖怎么做？（externals/MF shared）
- 子应用挂了如何不拖垮主应用？（隔离+降级）

## 落地/实践
- 先做最小拆分（路由级），再做共享依赖与治理
- 统一监控与错误上报，按子应用维度聚合
- 提供兜底页/降级开关，保证可用性

## 常见坑
- 只讲框架名词，不讲隔离/通信/发布治理
- 拆得过细导致首屏瀑布与依赖地狱
