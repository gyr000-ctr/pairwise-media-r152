# q25_cbt_cast

## 题面（可直接粘贴）

施法必须是一个显式状态机，而不是若干互斥布尔位的拼接；引导还要按时间补发脉冲事件。规格：构造参数 max_push 为非负有限数，tick_interval 为正有限数，否则抛 ValueError；start(now, duration, channel) 只能从 idle 或已完成态进入，duration 必须为正有限数，channel 必须为布尔，进入后状态为 casting（channel 为真则视作引导），返回新状态名；push(now, amount) 只在施法中生效，累计推条不超过 max_push，返回本次实际推条量，其他状态返回 0.0；推条同时把到期时刻向后平移同样的秒数；interrupt(now) 把进行中的施法置为 interrupted 并返回 True，其他状态返回 False；state(now) 在到期后返回 done；remaining(now) 返回剩余秒数，非施法状态返回 0.0；drain_events(now) 只在引导时按 tick_interval 补发事件，返回自上次调用以来应产生的脉冲序号列表并推进游标，非引导状态返回空列表；被打断或完成后游标重置。硬性能：二十万次 state 与 remaining 查询总耗时不得超过 0.6 秒；所有时间判定必须靠单一生效时刻做惰性比较，禁止维护额外的倒计时计数器。 工作目录为仓库内的 q25_cbt_cast/。 验收：cd q25_cbt_cast && python -m pytest tests -q。 实现只允许使用 Python 标准库。

## 运行方式

```bash
cd q25_cbt_cast && python -m pytest tests -q
```

初始 15 failed（实现前）。仅使用 Python 标准库。

## 字段

- 所属领域：游戏、图形与多媒体
- 子方向：游戏开发
- 任务类型：Bugfix
- 语言/框架：Python 3, pytest
- 环境可复现等级：无外部依赖
