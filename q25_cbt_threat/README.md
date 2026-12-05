# q25_cbt_threat

## 题面（可直接粘贴）

实现 ThreatTable：在高频加仇恨与低频衰减之间维护可快速取前 k 名的来源榜。规格：source 为非空字符串，amount 为非负有限数；add 累加并返回新值；decay(factor) 把全表乘以 [0,1] 内的系数；get 对未知来源返回 0；total 返回总和；top(k) 先按仇恨降序、同值按来源字典序升序返回，k 为 0 返回空表，k 超过来源数返回全部。结构性要求：必须维护带来源版本号的最大堆做懒删除，top 不得每次对所有来源排序。硬性能：2 万个来源累计 10 万次 add 后执行 1 万次 top(5)，总耗时不得超过 1.5 秒。 工作目录为仓库内的 q25_cbt_threat/。 验收：cd q25_cbt_threat && python -m pytest tests -q。 实现只允许使用 Python 标准库。

## 运行方式

```bash
cd q25_cbt_threat && python -m pytest tests -q
```

初始 15 failed（实现前）。仅使用 Python 标准库。

## 字段

- 所属领域：游戏、图形与多媒体
- 子方向：游戏开发
- 任务类型：Bugfix
- 语言/框架：Python 3, pytest
- 环境可复现等级：无外部依赖
