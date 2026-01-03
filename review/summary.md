
## Day 1

-  前端：JS 事件循环（宏任务/微任务顺序，Promise/await 的执行时机）
    
-  Go/后端：slice 底层结构（len/cap/扩容/引用共享）+ 常见坑
    
-  LeetCode：1 Two Sum（哈希）
    

## Day 2

-  前端：浏览器渲染流程（解析→样式→布局→绘制→合成）
    
-  Go/后端：map 底层与特性（无序、扩容、并发不安全原因）
    
-  LeetCode：217 Contains Duplicate（哈希）
    

## Day 3

-  前端：HTTP1.1 vs HTTP2 vs HTTP3 的核心差异
    
-  Go/后端：channel 基础（缓冲/无缓冲、close、读写行为）
    
-  LeetCode：242 Valid Anagram（计数/哈希）
    

## Day 4

-  前端：CORS 原理（简单请求/预检/响应头）
    
-  Go/后端：select 用法与公平性、default 的坑
    
-  LeetCode：344 Reverse String（双指针）
    

## Day 5

-  前端：Cookie / Session / Token / JWT：区别、风险、最佳实践
    
-  Go/后端：context 使用场景（超时/取消/传值规范）
    
-  LeetCode：125 Valid Palindrome（双指针）
    

## Day 6

-  前端：XSS 的类型与防护（CSP/转义/HttpOnly）
    
-  Go/后端：GMP 调度模型基本概念（G/M/P 各是什么）
    
-  LeetCode：20 Valid Parentheses（栈）
    

## Day 7（复盘日）

-  前端：CSRF 原理与防护（SameSite/Token/Referer）
    
-  Go/后端：goroutine 泄漏的常见原因 + 排查思路
    
-  LeetCode：704 Binary Search（二分）
    

---

## Day 8

-  前端：new 做了什么？原型链如何工作？
    
-  Go/后端：defer 执行顺序、return 赋值与 defer 修改（高频坑）
    
-  LeetCode：21 Merge Two Sorted Lists（链表）
    

## Day 9

-  前端：闭包是什么？常见坑（循环引用/内存/this）
    
-  Go/后端：逃逸分析是什么？怎么用编译参数查看？
    
-  LeetCode：141 Linked List Cycle（快慢指针）
    

## Day 10

-  前端：this 绑定规则（默认/隐式/显式/new）+ 箭头函数
    
-  Go/后端：interface 底层与 nil 接口陷阱（typed nil）
    
-  LeetCode：206 Reverse Linked List（链表）
    

## Day 11

-  前端：Promise 链式调用与错误捕获（then/catch/finally）
    
-  Go/后端：error 最佳实践（wrap、errors.Is/As、sentinel）
    
-  LeetCode：121 Best Time to Buy and Sell Stock（一次遍历）
    

## Day 12

-  前端：性能指标与工具（FCP/LCP/CLS/TTI，Performance 面板）
    
-  Go/后端：GC 大致流程 & 减少 GC 压力的方法
    
-  LeetCode：283 Move Zeroes（双指针）
    

## Day 13

-  前端：防抖/节流：区别、实现、适用场景
    
-  Go/后端：Mutex / RWMutex 适用场景与饥饿问题
    
-  LeetCode：232 Implement Queue using Stacks（栈/队列）
    

## Day 14（复盘日）

-  前端：前端模块化（ESM/CJS）与 tree-shaking 条件
    
-  Go/后端：atomic 的适用边界，什么时候该用锁
    
-  LeetCode：977 Squares of a Sorted Array（双指针）
    

---

## Day 15

-  前端：React 渲染与更新机制，key 的作用与坑
    
-  Go/后端：net/http 请求生命周期（超时、连接复用、Transport）
    
-  LeetCode：3 Longest Substring Without Repeating Characters（滑窗）
    

## Day 16

-  前端：Vue3 响应式原理（Proxy），computed vs watch
    
-  Go/后端：MySQL 索引（B+Tree）、覆盖索引、回表
    
-  LeetCode：438 Find All Anagrams in a String（滑窗）
    

## Day 17

-  前端：路由 hash/history 原理，刷新 404 如何解决
    
-  Go/后端：事务隔离级别（脏读/不可重复读/幻读）
    
-  LeetCode：560 Subarray Sum Equals K（前缀和+哈希）
    

## Day 18

-  前端：前端工程化：Webpack vs Vite 为什么 Vite 快
    
-  Go/后端：Explain 怎么看？如何定位慢 SQL
    
-  LeetCode：102 Binary Tree Level Order Traversal（BFS）
    

## Day 19

-  前端：CSS BFC、层叠上下文、z-index 常见坑
    
-  Go/后端：连接池（DB 连接池参数怎么设、为什么会耗尽）
    
-  LeetCode：104 Maximum Depth of Binary Tree（递归）
    

## Day 20

-  前端：跨标签页通信方案（BroadcastChannel/localStorage/postMessage）
    
-  Go/后端：Redis 五种结构与典型场景（缓存/计数/榜单）
    
-  LeetCode：94 Binary Tree Inorder Traversal（树遍历）
    

## Day 21（复盘日）

-  前端：前端安全综合：XSS/CSRF/Clickjacking/Token 存哪
    
-  Go/后端：缓存一致性 Cache Aside 流程与坑（穿透/击穿/雪崩）
    
-  LeetCode：226 Invert Binary Tree（递归）
    

---

## Day 22

-  前端：TypeScript 泛型：约束、默认值、分布式条件类型概念
    
-  Go/后端：限流算法（令牌桶/漏桶）与实现思路
    
-  LeetCode：46 Permutations（回溯）
    

## Day 23

-  前端：React Hooks 常见坑（依赖数组、闭包、useMemo/useCallback）
    
-  Go/后端：熔断/降级/重试：什么时候用，怎么配
    
-  LeetCode：78 Subsets（回溯）
    

## Day 24

-  前端：SSR/CSR/SSG 的取舍，水合（hydrate）是什么
    
-  Go/后端：幂等怎么做（唯一键/去重表/Token）
    
-  LeetCode：39 Combination Sum（回溯）
    

## Day 25

-  前端：组件设计：受控/非受控、插槽/组合、可访问性 a11y
    
-  Go/后端：消息队列基础：at-least-once/exactly-once 的含义
    
-  LeetCode：347 Top K Frequent Elements（桶/堆）
    

## Day 26

-  前端：长列表性能优化（虚拟列表/分片/懒加载）
    
-  Go/后端：Kafka/RabbitMQ 基本对比与适用场景
    
-  LeetCode：215 Kth Largest Element in an Array（堆/快选）
    

## Day 27

-  前端：图片优化（格式选择、响应式图片、懒加载、预加载）
    
-  Go/后端：分布式锁正确姿势（续租/误删/超时/Redlock 争议点）
    
-  LeetCode：739 Daily Temperatures（单调栈）
    

## Day 28（复盘日）

-  前端：如何做前端监控（错误/性能/埋点），关键字段有哪些
    
-  Go/后端：日志规范与链路追踪（traceId/spanId）
    
-  LeetCode：503 Next Greater Element II（单调栈）
    

---

## Day 29

-  前端：编译/构建产物分析：bundle 过大怎么定位
    
-  Go/后端：CAP/BASE & 常见一致性方案（最终一致/补偿）
    
-  LeetCode：200 Number of Islands（DFS/BFS）
    

## Day 30

-  前端：WebSocket vs SSE vs Long Polling
    
-  Go/后端：服务发现与负载均衡策略（RR/WRR/LC/IPHash）
    
-  LeetCode：994 Rotting Oranges（BFS）
    

## Day 31

-  前端：表单与状态管理：何时用 Redux/Pinia/Zustand
    
-  Go/后端：API 设计：分页/排序/过滤/错误码规范
    
-  LeetCode：207 Course Schedule（拓扑/图）
    

## Day 32

-  前端：前端测试：单测/集成/e2e，分别测什么
    
-  Go/后端：灰度发布/回滚策略（流量、版本、指标）
    
-  LeetCode：33 Search in Rotated Sorted Array（二分）
    

## Day 33

-  前端：微前端是什么？常见实现（qiankun/Module Federation）
    
-  Go/后端：短链系统设计要点（冲突、缓存、过期、统计）
    
-  LeetCode：49 Group Anagrams（哈希）
    

## Day 34

-  前端：浏览器存储（localStorage/sessionStorage/indexedDB）取舍
    
-  Go/后端：分库分表：什么时候做？分片键怎么选？
    
-  LeetCode：208 Implement Trie（字典树）
    

## Day 35（复盘日）

-  前端：Worker/Service Worker 分别做什么？PWA 核心点
    
-  Go/后端：线上排障流程（指标→日志→链路→回滚）
    
-  LeetCode：128 Longest Consecutive Sequence（哈希）
    

---

## Day 36

-  前端：CSS 动画与性能（transform/opacity、合成层）
    
-  Go/后端：pprof 怎么用？CPU/内存/阻塞分析思路
    
-  LeetCode：295 Find Median from Data Stream（双堆）
    

## Day 37

-  前端：Canvas/WebGL 基本应用场景与性能注意点
    
-  Go/后端：Go 内存模型与 data race 的本质
    
-  LeetCode：684 Redundant Connection（并查集）
    

## Day 38

-  前端：权限控制：路由守卫/按钮权限/数据权限如何落地
    
-  Go/后端：RBAC/ABAC 设计与多租户隔离
    
-  LeetCode：621 Task Scheduler（贪心/计数）
    

## Day 39

-  前端：前端国际化 i18n：方案、语言包、性能
    
-  Go/后端：读写分离：延迟怎么处理？一致性怎么保证？
    
-  LeetCode：155 Min Stack（栈）
    

## Day 40

-  前端：组件库设计：主题/样式隔离/按需加载/版本策略
    
-  Go/后端：上传系统设计：断点续传/秒传/分片合并
    
-  LeetCode：54 Spiral Matrix（模拟）
    

## Day 41

-  前端：如何做“可恢复”的错误边界（React ErrorBoundary 等）
    
-  Go/后端：评论/点赞系统设计：写多读多怎么选结构
    
-  LeetCode：322 Coin Change（DP）
    

## Day 42（复盘日）

-  前端：把你做过的“性能优化”讲成 STAR（数据要量化）
    
-  Go/后端：把你做过的“排障”讲成 STAR（关键转折点）
    
-  LeetCode：198 House Robber（DP）
    

---

## Day 43

-  前端：前端可观测性：Sentry/SourceMap 上传与安全
    
-  Go/后端：订单系统：库存带来的并发问题怎么处理
    
-  LeetCode：70 Climbing Stairs（DP）
    

## Day 44

-  前端：前端缓存策略：HTTP 缓存 + SW 缓存怎么配合
    
-  Go/后端：消息重试与死信队列：如何避免重复消费
    
-  LeetCode：139 Word Break（DP）
    

## Day 45

-  前端：数据请求层设计：重试、取消、并发控制
    
-  Go/后端：Go 并发题：生产者-消费者 + 优雅退出
    
-  LeetCode：300 Longest Increasing Subsequence（DP/二分）
    

## Day 46

-  前端：monorepo：pnpm workspace、依赖提升、版本管理
    
-  Go/后端：配置管理：环境隔离、密钥管理、热更新
    
-  LeetCode：1143 Longest Common Subsequence（DP）
    

## Day 47

-  前端：构建发布：CI/CD 基本流水线、如何做预发验证
    
-  Go/后端：搜索建议/前缀搜索：倒排/Trie/缓存
    
-  LeetCode：152 Maximum Product Subarray（DP）
    

## Day 48

-  前端：你项目的核心难点是什么？你怎么推动落地？
    
-  Go/后端：API 网关做什么？鉴权/限流/灰度怎么接
    
-  LeetCode：5 Longest Palindromic Substring（中心扩展/DP）
    

## Day 49（复盘日）

-  前端：整理 10 个“必讲项目亮点”（每个 30 秒版本）
    
-  Go/后端：整理 10 个“高频后端问题”的标准答法
    
-  LeetCode：416 Partition Equal Subset Sum（DP）
    

---

## Day 50

-  前端：前端面试手写题：深拷贝要考虑哪些类型？
    
-  Go/后端：排行榜系统：实时/准实时/离线 3 种方案
    
-  LeetCode：62 Unique Paths（DP）
    

## Day 51

-  前端：前端面试手写题：实现 EventEmitter（on/off/once/emit）
    
-  Go/后端：熔断器设计：半开状态怎么恢复？指标怎么定？
    
-  LeetCode：64 Minimum Path Sum（DP）
    

## Day 52

-  前端：前端面试手写题：实现 Promise.all / allSettled
    
-  Go/后端：权限系统：资源模型怎么抽象？怎么审计？
    
-  LeetCode：53 Maximum Subarray（Kadane）
    

## Day 53

-  前端：前端面试手写题：实现 debounce/throttle（带取消）
    
-  Go/后端：监控体系：指标/日志/追踪 三件套怎么搭
    
-  LeetCode：131 Palindrome Partitioning（回溯综合）
    

## Day 54

-  前端：前端面试手写题：实现并发控制的请求池（p-limit）
    
-  Go/后端：服务容量评估：QPS、RT、线程/连接数怎么估
    
-  LeetCode：105 Construct Binary Tree from Preorder and Inorder（树构造）
    

## Day 55

-  前端：前端面试手写题：实现懒加载图片（IntersectionObserver）
    
-  Go/后端：数据库迁移：灰度字段/双写/回填/切流
    
-  LeetCode：543 Diameter of Binary Tree（递归）
    

## Day 56（复盘日）

-  前端：模拟面试：用 2 分钟讲项目 + 2 分钟讲优化
    
-  Go/后端：模拟面试：用 2 分钟讲系统设计 + trade-off
    
-  LeetCode：347 Top K Frequent Elements（再做一遍，要求更快）
    

---

## Day 57

-  前端：开放题：你如何设计一个“动态歌词组件”的架构与性能策略
    
-  Go/后端：开放题：如何设计一个“高并发评论服务”（热点、缓存、异步）
    
-  LeetCode：560 Subarray Sum Equals K（再做一遍，巩固前缀和）
    

## Day 58

-  前端：开放题：你如何做一次“线上白屏”排查？步骤是什么？
    
-  Go/后端：开放题：你如何做一次“CPU 飙升”排查？pprof 怎么走
    
-  LeetCode：200 Number of Islands（再做一遍，巩固 DFS/BFS）
    

## Day 59

-  前端：开放题：你如何给团队建立前端规范（lint/commit/CI/组件库）
    
-  Go/后端：开放题：你如何给服务建立稳定性体系（限流/熔断/降级/演练）
    
-  LeetCode：3 Longest Substring Without Repeating Characters（再做一遍，巩固滑窗）
    

## Day 60（总复盘）

-  前端：整理“前端 30 题口述提纲”（每题 30 秒）
    
-  Go/后端：整理“Go/后端 30 题口述提纲”（每题 30 秒）
    
-  LeetCode：207 Course Schedule（再做一遍，巩固图/拓扑）
    