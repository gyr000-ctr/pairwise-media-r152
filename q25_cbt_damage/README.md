# q25_cbt_damage

## 题面（可直接粘贴）

战斗结算是一条分层管线：先扣护甲，再乘百分比减伤，最后按入队顺序吃掉护盾，溢出才落到生命。规格：构造参数 hp 为非负有限数；add_shield(amount) 压入一层护盾并返回当前层数，amount 必须为非负有限数；hit(raw, flat, pct, channel) 返回 (实际扣血, 本层被护盾吸收量)，两层数值都不得为负。通道规则：physical 先减 flat 再乘 (1-pct)；element 只乘 (1-pct)；true 两者都不吃。flat 必须非负，pct 必须落在 [0,1]，raw 必须非负有限，channel 只接受三种取值否则抛 ValueError。护盾按加入顺序消耗，一层被部分吃穿后队首保留残余量；生命扣到零为止不再下滑。shields_total() 返回全部护盾剩余之和，absorbed() 返回历史累计吸收量，layers() 返回未耗尽层数，hp() 返回当前生命。不变量：任意时刻 shields_total() 加上 absorbed() 必须等于历史注入总量，两次读数不得互相打架。硬性能：注入两千层护盾后连续结算二十万次，总耗时不得超过 1.5 秒；每次结算只允许触碰队首一层，禁止复制或从头扫描护盾队列。 工作目录为仓库内的 q25_cbt_damage/。 验收：cd q25_cbt_damage && python -m pytest tests -q。 实现只允许使用 Python 标准库。

## 运行方式

```bash
cd q25_cbt_damage && python -m pytest tests -q
```

初始 15 failed（实现前）。仅使用 Python 标准库。

## 字段

- 所属领域：游戏、图形与多媒体
- 子方向：游戏开发
- 任务类型：Bugfix
- 语言/框架：Python 3, pytest
- 环境可复现等级：无外部依赖
