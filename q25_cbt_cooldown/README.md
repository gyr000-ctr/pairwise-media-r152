# q25_cbt_cooldown

## 题面（可直接粘贴）

实现 CooldownScheduler：按技能维护充能队列，让数万技能下的施放与查询保持常数级摊还成本。规格：specs 把技能名映射到 (冷却秒数, 充能数)，冷却必须为正有限数，充能数必须为不小于 1 的整数；cast(name, now) 在 now 时刻消耗一层充能并登记一次完成时刻，无充能时返回 False，未知技能抛 ValueError；ready(name, now) 返回此刻可用层数；next_ready(now) 返回全局最近的完成时刻，没有待完成充能返回 None。结构性要求：每个技能必须维护独立的按完成时刻排序的待补充队列，并用一个全局最小堆串起所有技能，任何查询都不得遍历全部技能。硬性能：4000 个技能上执行 15 万次 cast 与 ready 混合操作，总耗时不得超过 1.5 秒。 工作目录为仓库内的 q25_cbt_cooldown/。 验收：cd q25_cbt_cooldown && python -m pytest tests -q。 实现只允许使用 Python 标准库。

## 运行方式

```bash
cd q25_cbt_cooldown && python -m pytest tests -q
```

初始 15 failed（实现前）。仅使用 Python 标准库。

## 字段

- 所属领域：游戏、图形与多媒体
- 子方向：游戏开发
- 任务类型：Bugfix
- 语言/框架：Python 3, pytest
- 环境可复现等级：无外部依赖
