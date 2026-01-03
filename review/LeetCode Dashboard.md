
```dataviewjs
const pages = dv.pages('"review/leetcode"').where(p => p.track === "leetcode");
const total = pages.length;
const todo = pages.where(p => p.status === "todo").length;
const doing = pages.where(p => p.status === "doing").length;
const done = pages.where(p => p.status === "done").length;
dv.paragraph(`进度：<progress value="${done}" max="${total}"></progress> ${done}/${total} done（todo ${todo} / doing ${doing} / done ${done}）`);
```

## 按 Day

```dataview
TABLE file.link AS 题目, status AS 状态
FROM "review/leetcode"
WHERE track = "leetcode"
SORT day ASC, file.name ASC
GROUP BY day
```

## 未完成

```dataview
TABLE file.link AS 题目, status AS 状态, day AS Day
FROM "review/leetcode"
WHERE track = "leetcode" AND status != "done"
SORT day ASC, status ASC, file.name ASC
```

