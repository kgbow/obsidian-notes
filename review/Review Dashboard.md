
> 需要先在 Obsidian 启用 Dataview 插件（社区插件）。

## 分目录入口

- `[[review/frontend/Dashboard]]`
- `[[review/backend/Dashboard]]`
- `[[review/leetcode/Dashboard]]`

## 总览进度（整体 + 各目录）

```dataviewjs
const all = dv.pages('"review"').where(p => p.track && p.status);
const tracks = ["frontend", "backend", "leetcode"];

function stats(pages) {
  const total = pages.length;
  const todo = pages.where(p => p.status === "todo").length;
  const doing = pages.where(p => p.status === "doing").length;
  const done = pages.where(p => p.status === "done").length;
  const pct = total ? Math.round((done / total) * 100) : 0;
  return { total, todo, doing, done, pct };
}

const overall = stats(all);
dv.paragraph(`整体：<progress value="${overall.done}" max="${overall.total}"></progress> ${overall.done}/${overall.total} done（${overall.pct}%）`);

const rows = tracks.map(track => {
  const pages = all.where(p => p.track === track);
  const s = stats(pages);
  const link = track === "frontend"
    ? dv.fileLink("review/frontend/Dashboard.md", false, "frontend")
    : track === "backend"
      ? dv.fileLink("review/backend/Dashboard.md", false, "backend")
      : dv.fileLink("review/leetcode/Dashboard.md", false, "leetcode");
  return [link, s.total, s.todo, s.doing, s.done, `${s.pct}%`];
});

dv.table(["目录", "Total", "Todo", "Doing", "Done", "Done%"], rows);
```

## 总览（按 Day 分组）

```dataview
TABLE file.link AS 题目, track AS 分类, status AS 状态
FROM "review"
WHERE track != null
SORT day ASC, track ASC, file.name ASC
GROUP BY day
```
