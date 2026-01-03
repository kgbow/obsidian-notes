---
day: 2
track: frontend
status: doing
source: "[[review/summary.md]]"
title: 浏览器渲染流程（解析→样式→布局→绘制→合成）
---

# 浏览器渲染流程（从 URL 到像素）

## 30 秒回答
浏览器拿到 HTML 后会解析成 DOM，同时解析 CSS 得到 CSSOM，然后把二者合成渲染树（render tree）。接着进行布局（layout/reflow）计算每个盒子的几何信息，再把各层绘制（paint）成位图，最后合成（composite）把多个图层交给 GPU 叠加显示。性能优化的核心是：减少布局、减少绘制、尽量只做合成（比如 transform/opacity）。

## 渲染主链路（面试口述版）
- Parse HTML → DOM
- Parse CSS → CSSOM
- DOM + CSSOM → Render Tree（不包含 `display:none`）
- Layout（计算位置/尺寸）
- Paint（把边框/文字/背景画成位图）
- Composite（图层合成，可能由 GPU 完成）

## 关键概念
- 回流/重排（reflow/layout）：影响几何信息（宽高/位置/字体等），代价高。
- 重绘（repaint/paint）：几何不变但像素变了（颜色、阴影等）。
- 合成（composite）：不重新 layout/paint，只改图层变换（`transform`/`opacity` 常见）。
- 图层（layer）：不是所有元素都是独立图层；`position: fixed`、`transform`、`will-change` 等可能提升为合成层（有内存代价）。

## 常见追问
- `display:none` vs `visibility:hidden` 的渲染差异？（前者不进渲染树；后者占位会 paint）
- 为什么读写布局会卡？怎么避免“布局抖动”？（批量读、批量写；避免在循环里读 `offsetHeight` 再写 style）
- `transform: translateZ(0)` / `will-change` 有什么好处和坏处？（促合成但会占用显存/内存，别滥用）
- 触发回流的属性有哪些？（尺寸、位置、字体、`display`、`margin` 等；回答“影响几何”即可）

## 优化 checklist（能落地的说法）
- 动画优先用 `transform/opacity`，避免 `top/left`。
- 避免频繁 DOM 读写交错：把读写分离（或用 `requestAnimationFrame`）。
- 大列表：虚拟列表、分片渲染（`requestIdleCallback`/`setTimeout` 切片）。
- 图片：合理尺寸、懒加载、避免超大阴影/滤镜。
