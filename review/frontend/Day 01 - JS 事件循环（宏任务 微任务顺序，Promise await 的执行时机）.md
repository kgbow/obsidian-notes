---
day: 1
track: frontend
status: done
source: "[[review/summary.md]]"
title: JS 事件循环（宏任务 微任务顺序，Promise await 的执行时机）
---
# JS 事件循环（宏任务/微任务、Promise/await 时机）

## 30 秒回答
JS 在浏览器/Node 里是“单线程执行 + 事件循环调度”。同步代码先跑完；每一轮循环先取一个宏任务（task）执行，执行过程中产生的微任务（microtask）会在“本轮宏任务结束后、下一轮宏任务开始前”清空。`Promise.then/catch/finally`、`queueMicrotask` 属于微任务；`setTimeout`/`setInterval`、I/O、UI 事件回调通常是宏任务。`async/await` 本质是 Promise：`await` 之后的代码会被安排到微任务队列里继续执行。


## 关键点（记住就够用）
- 同步栈清空后才会处理队列；微任务优先于下一轮宏任务。
- 微任务会“清空到队列为空”为止（可能导致长时间占用，卡 UI）。
- `await x` 等价于 `Promise.resolve(x).then(继续执行)`（因此是微任务）。
- 浏览器还有渲染时机：通常在一次宏任务结束、且微任务清空后，才有机会进行渲染（具体受实现影响）。

## 常见追问（面试最爱）
- `setTimeout(fn, 0)` 为什么不立刻执行？（要等当前调用栈清空 + 进入下一轮宏任务）
- `Promise.then` 和 `setTimeout` 谁先？（同一轮宏任务结束先清微任务，所以 `then` 先）
- `async/await` 和 `Promise.then` 的执行顺序？（都在微任务队列，按入队顺序）
- Node.js 的 `process.nextTick`、`setImmediate` 怎么排？（`nextTick` 优先级更高；`setImmediate` 在 check 阶段，细节因版本/场景而异）

## 容易踩的坑
- 在微任务里递归排微任务：`queueMicrotask(loop)` 可能“饿死”渲染/宏任务。
- 把“事件循环模型”背成固定顺序：浏览器/Node 不同，浏览器里渲染/计时器也有实现差异，答题时说清“通常/一般”更稳。

## 小例子（写出来就能讲清）
```js
console.log(1);
setTimeout(() => console.log('timeout'), 0);
Promise.resolve()
  .then(() => console.log('then1'))
  .then(() => console.log('then2'));
(async () => {
  console.log('async start');
  await 0;
  console.log('after await');
})();
console.log(2);
// 输出通常是：1, async start, 2, then1, after await, then2, timeout
```
