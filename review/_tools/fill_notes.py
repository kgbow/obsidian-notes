# -*- coding: utf-8 -*-
from __future__ import annotations

import argparse
import re
from pathlib import Path


def parse_frontmatter(text: str) -> tuple[str | None, str]:
    lines = text.splitlines(True)
    if not lines or lines[0].strip() != "---":
        return None, text
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            fm = "".join(lines[: i + 1]) + "\n"
            body = "".join(lines[i + 1 :])
            return fm, body
    return None, text


def yaml_field(frontmatter: str, key: str) -> str | None:
    match = re.search(rf"^{re.escape(key)}:\s*(.*)\s*$", frontmatter, flags=re.M)
    if not match:
        return None
    raw = match.group(1).strip()
    if raw.startswith('"') and raw.endswith('"'):
        raw = raw[1:-1]
    return raw


def bullets(items: list[str]) -> str:
    return "\n".join([f"- {x}" for x in items])


def sec(title: str, content: str) -> str:
    content = content.strip("\n")
    return f"## {title}\n{content}\n\n"


def code(lang: str, body: str) -> str:
    body = body.strip("\n")
    return f"```{lang}\n{body}\n```\n\n"


def base_note(
    title: str,
    answer: str,
    keypoints: list[str],
    followups: list[str],
    practice: list[str],
    pitfalls: list[str],
    extra: str = "",
) -> str:
    return (
        f"# {title}\n\n"
        + sec("30 秒回答", answer)
        + sec("核心点", bullets(keypoints))
        + sec("追问（八股 + 深挖）", bullets(followups))
        + sec("落地/实践", bullets(practice))
        + sec("常见坑", bullets(pitfalls))
        + (extra or "")
    ).rstrip() + "\n"


def frontend_content(title: str) -> str:
    t = title

    if "XSS" in t:
        return base_note(
            t,
            "XSS 是把恶意脚本注入页面并在用户浏览器执行，目标是窃取凭证、冒充操作或篡改页面。防护主线：输出编码（按上下文）+ CSP + 减少危险 DOM API + HttpOnly/Secure Cookie。",
            [
                "类型：反射型/存储型/DOM 型",
                "危险点：innerHTML/拼 URL/事件属性/不可信富文本",
                "CSP：用 nonce/hash 收紧 script-src，逐步禁用 inline/eval",
                "凭证：敏感 Cookie 用 HttpOnly + Secure + SameSite",
            ],
            [
                "HttpOnly 能防什么/不能防什么？",
                "CSP Report-Only 怎么灰度？",
                "富文本/Markdown 如何安全渲染？",
            ],
            [
                "封装安全渲染组件，禁用 innerHTML 直写",
                "先上 CSP Report-Only，上报后再收紧",
                "依赖治理（SCA）+ 禁止未知第三方脚本",
            ],
            [
                "把“过滤输入”当万能（应做输出编码）",
                "只讲概念不讲落地（CSP/模板/规范）",
            ],
        )

    if "CSRF" in t:
        return base_note(
            t,
            "CSRF 利用浏览器自动携带 Cookie，让用户在已登录态下发起非预期写操作。组合防护：SameSite + CSRF Token + 校验 Origin/Referer + 关键操作二次确认。",
            [
                "CSRF 是跨站写，和 CORS 不是一回事",
                "SameSite=Lax 默认已能挡住大量场景",
                "Token 防护要服务端校验且与 session/用户绑定",
            ],
            [
                "为什么 Bearer Token 相对不易 CSRF？",
                "SameSite=Lax 对第三方登录有什么影响？",
                "GET 也能 CSRF 吗？（如果你用 GET 做写）",
            ],
            [
                "写接口统一要求 JSON + token",
                "服务端中间件校验 Origin/Token",
                "敏感操作加一次性 token/验证码/二次确认",
            ],
            [
                "把 CORS 当 CSRF 防护",
                "写接口用 GET 或无 token 校验",
            ],
        )

    if t.startswith("React Hooks"):
        return base_note(
            t,
            "Hooks 的坑主要来自闭包与依赖：effect 里读到的是某次渲染的快照；依赖缺失会用旧值，依赖过多会频繁执行。useMemo/useCallback 是优化工具，先定位瓶颈再用。",
            [
                "依赖数组：用到了什么就依赖什么（或改写为函数式更新/refs）",
                "闭包陷阱：定时器/事件回调读旧 state",
                "竞态：请求返回顺序不确定，需要取消或丢弃旧响应",
            ],
            [
                "useEffect vs useLayoutEffect？",
                "为什么“只跑一次”的 effect 可能是 bug？",
                "useMemo/useCallback 什么时候能真正省时间？",
            ],
            [
                "异步请求用 AbortController 或 requestId 丢弃过期响应",
                "事件回调用 setState(prev=>...) 或 useRef 保存最新值",
                "开启 eslint-plugin-react-hooks，减少漏依赖",
            ],
            [
                "为了消除依赖警告随意禁用规则",
                "滥用 useMemo/useCallback 增加复杂度却无收益",
            ],
        )

    if "微前端" in t:
        return base_note(
            t,
            "微前端把大应用拆成可独立开发/部署的子应用，适合多团队协作与技术迁移。实现有基座路由加载（qiankun/single-spa）、构建时模块联邦（Module Federation）等。落地关键是隔离、通信、性能与治理。",
            [
                "隔离：CSS/JS 作用域、全局污染、运行时沙箱",
                "通信：事件总线/共享 store/postMessage",
                "性能：共享依赖、预加载、首屏拆分",
                "治理：版本、灰度、监控、降级与回滚",
            ],
            [
                "为什么小项目不适合微前端？（成本>收益）",
                "共享依赖怎么做？（externals/MF shared）",
                "子应用挂了如何不拖垮主应用？（隔离+降级）",
            ],
            [
                "先做最小拆分（路由级），再做共享依赖与治理",
                "统一监控与错误上报，按子应用维度聚合",
                "提供兜底页/降级开关，保证可用性",
            ],
            [
                "只讲框架名词，不讲隔离/通信/发布治理",
                "拆得过细导致首屏瀑布与依赖地狱",
            ],
        )

    if "手写题" in t:
        return base_note(
            t,
            "手写题建议：先说清 API 与边界，再写最小可运行版本，最后补 corner cases（取消/错误/并发/顺序）并说明复杂度。",
            ["先写数据结构/状态变量", "补输入输出与边界", "说明时间/空间复杂度"],
            ["如何支持取消？", "如何处理异常？", "如何保证顺序/并发安全？"],
            ["先通过最小功能，再迭代增强（cancel/timeout）", "配合单测验证"],
            ["上来就写大段代码不讲边界", "遗漏错误处理/取消机制"],
        )

    if t.startswith("开放题："):
        return base_note(
            t,
            "开放题优先做需求澄清，然后按“架构-关键路径-指标-风险与取舍-验证”展开，给出可落地方案。",
            ["先问清：QPS/RT/一致性/成本", "画数据流与模块边界", "列 trade-off 与回滚预案"],
            ["如果流量翻 10 倍怎么办？", "关键指标是什么？", "如何灰度与回滚？"],
            ["用监控数据闭环（性能/错误率/RT）", "分阶段落地与验证"],
            ["只堆名词不讲流程与指标", "没有回滚/降级方案"],
        )

    if t.startswith("模拟面试") or t.startswith("整理") or "STAR" in t:
        return base_note(
            t,
            "这类题关键是结构化表达：用固定模板保证“问题-动作-结果-复盘”闭环，并能量化结果。",
            ["准备固定提纲覆盖能力维度", "每个点都量化（指标/成本/时长）", "准备追问链路（证据/验证/取舍）"],
            ["证据链是什么？（监控/截图/日志）", "如何证明不是运气？", "如何避免回归？"],
            ["提前准备数据与截图（Lighthouse/监控）", "用灰度/AB/回归验证"],
            ["只讲过程不讲结果", "结果不量化/不可验证"],
        )

    return base_note(
        t,
        "按“定义-机制-场景-边界”回答：一句话结论 + 核心流程 + trade-off + 一个落地案例（指标/验证）。",
        ["一句话定义", "核心机制/流程（2-3 点）", "对比点与边界条件"],
        ["它解决什么问题？代价是什么？", "与相似方案怎么对比？", "线上如何定位验证？"],
        ["给一个你项目里的使用场景", "说明验证方式（监控/压测/回归）"],
        ["只背概念不讲落地", "没有指标与证据链"],
    )


def backend_content(title: str) -> str:
    t = title

    if t.startswith("pprof 怎么用"):
        return base_note(
            t,
            "pprof 用于性能剖析：CPU 看热点调用栈，heap 看分配/存活，block/mutex 看阻塞与锁竞争。流程：先用指标确认问题，再抓 profile，对比前后版本验证优化。",
            ["CPU：profile 采样 30s 找热点", "heap：allocs vs inuse 区分分配/存活", "mutex/block：分析锁竞争/阻塞"],
            ["如何避免采样影响线上？（低频/灰度）", "怎么看火焰图/累计时间？", "优化如何验证无回归？"],
            ["把 /debug/pprof 挂在内网或加鉴权", "用压测/灰度对比前后 profile"],
            ["没证据就“拍脑袋优化”", "只看 top 不看调用路径导致误判"],
        )

    if t.startswith("分布式锁"):
        return base_note(
            t,
            "Redis 分布式锁常用：SET key value NX PX（带唯一 value），解锁用 Lua 校验 value 再 DEL 防误删。要处理超时、续租与锁过期导致并发执行风险；Redlock 有争议，面试能说明故障模型与取舍即可。",
            ["加锁：SET NX PX + 唯一 value", "解锁：Lua 校验 value", "续租：watchdog（谨慎）", "超时：临界区要短或可续租"],
            ["为什么必须校验 value？（防误删）", "锁过期但业务没完怎么办？", "Redlock 争议点是什么？"],
            ["临界区尽量短；必要时用续租 + 兜底补偿", "把幂等/去重作为基础能力减少锁需求"],
            ["把锁当万能（吞吐下降/死锁风险）", "无校验解锁导致误删他人锁"],
        )

    if t.startswith("GMP"):
        return base_note(
            t,
            "GMP：G 是 goroutine，M 是 OS 线程，P 是调度上下文（运行队列）。调度器把可运行 G 分配到拥有 P 的 M 上，通过本地队列/全局队列/work stealing 平衡负载。",
            ["G/M/P 职责与关系", "GOMAXPROCS 决定 P 数（并行度）", "阻塞 syscall 时 P 可让给其他 M"],
            ["work stealing 怎么做？", "GOMAXPROCS 改变什么？", "怎么观测调度开销？（trace/pprof）"],
            ["关注阻塞点（锁/I-O）与 goroutine 数量趋势", "pprof goroutine 聚类定位泄漏/阻塞"],
            ["把 goroutine 数量当并行度", "无超时导致 goroutine 堵住"],
        )

    if t.startswith("GC 大致流程"):
        return base_note(
            t,
            "Go GC 是并发标记-清扫，尽量降低 STW。降低 GC 压力核心：减少分配、降低对象存活时间、复用内存。",
            ["预分配 slice/map", "减少临时对象", "sync.Pool 复用短生命周期对象", "减少指针数量降低扫描成本"],
            ["写屏障是什么？", "怎么观测 GC？（gctrace/pprof）", "为什么堆分配多会慢？"],
            ["pprof heap/allocs 找热点分配", "热点路径减少临时对象/复用 buffer"],
            ["不 profile 直接“优化 GC”", "滥用 sync.Pool 导致复杂度上升"],
        )

    if t.startswith("模拟面试") or t.startswith("整理") or t.startswith("开放题：") or "STAR" in t:
        return base_note(
            t,
            "后端开放题/系统设计题优先结构化：需求澄清→读写流程→数据模型→一致性与幂等→稳定性（限流/熔断/降级）→灰度与回滚。",
            ["先问清：QPS/RT/一致性/成本", "画出数据流与模块边界", "列出 trade-off 与回滚预案"],
            ["流量翻倍怎么办？", "一致性怎么保证？", "如何监控与告警？"],
            ["压测 + 灰度验证", "三件套（指标/日志/追踪）闭环定位"],
            ["只堆名词不讲流程", "没有指标与验证方法"],
        )

    return base_note(
        t,
        "按“定义-机制-场景-边界”回答：一句话结论 + 核心流程 + trade-off + 一个落地案例（指标/验证）。",
        ["一句话定义", "核心机制/流程（2-3 点）", "边界条件与 trade-off"],
        ["它解决什么问题？代价是什么？", "与相似方案怎么对比？", "线上如何定位验证？"],
        ["给一个项目场景（缓存/DB/并发）", "说明监控/压测/回归方法"],
        ["只背概念不讲落地", "没有证据链"],
    )


def should_rewrite(body: str, rewrite_all: bool) -> bool:
    if rewrite_all:
        return True
    stripped = body.strip()
    if stripped == "":
        return True
    # Heuristic for garbled notes created by a non-UTF8 script pipe (full of ???)
    if "???" in body:
        return True
    return False


def fill_track(track: str, rewrite_all: bool) -> tuple[int, int, list[str]]:
    folder = Path("review") / track
    updated = 0
    skipped = 0
    errors: list[str] = []

    for path in sorted(folder.glob("Day *.md")):
        text = path.read_text(encoding="utf-8")
        fm, body = parse_frontmatter(text)
        if fm is None:
            skipped += 1
            continue
        if not should_rewrite(body, rewrite_all):
            skipped += 1
            continue

        title = yaml_field(fm, "title") or path.stem
        content = frontend_content(title) if track == "frontend" else backend_content(title)
        try:
            path.write_text(fm + "\n" + content, encoding="utf-8")
            updated += 1
        except Exception as e:
            errors.append(f"{path.as_posix()}: {e}")

    return updated, skipped, errors


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rewrite-all", action="store_true", help="rewrite even non-empty notes")
    args = parser.parse_args()

    fe_u, fe_s, fe_e = fill_track("frontend", args.rewrite_all)
    be_u, be_s, be_e = fill_track("backend", args.rewrite_all)

    print(f"frontend updated={fe_u} skipped={fe_s} errors={len(fe_e)}")
    print(f"backend  updated={be_u} skipped={be_s} errors={len(be_e)}")
    if fe_e or be_e:
        for line in (fe_e + be_e)[:10]:
            print(" -", line)
        raise SystemExit(1)


if __name__ == "__main__":
    main()

