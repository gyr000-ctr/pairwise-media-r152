"""增益要靠集合来管：同名叠层、同组互斥、到期自清，三种刷新策略各有口径。规格：构造参数 max_stacks 为不小于 1 的整数，否则抛 ValueError；apply(name, duration, group, power, policy) 施加增益并返回当前层数；duration 必须为正有限数，group 必须是非空字符串，power 必须是数字且不能是 bool，policy 只接受 refresh、extend、stack；refresh 把到期时刻重置为 now 加 duration 且层数不变；extend 把到期时刻加上 duration 且层数不变；stack 层数加一并夹到 max_stacks，同时重置到期时刻；同名首次施加时层数为 1。同一 group 内只保留 power 最大的一条生效，power 相同时保留先施加的那条，落败方整条移除；tick(dt) 推进时间并清理到期条目，dt 不能为负；stacks(name) 返回层数，未知名称返回 0；remaining(name) 返回剩余时长，未生效返回 0.0；remove(name) 移除条目并返回是否存在；active() 按 power 降序、同 power 按施加序号返回生效名称；modifier() 返回 1.0 加 0.1 乘各生效条目层数之和。硬性能：十万次 tick 与 apply 混合调用总耗时不得超过 1.0 秒；到期清理只允许处理堆顶到期项，禁止每次 tick 遍历全部增益。"""


class StatusStack:
    """增益要靠集合来管：同名叠层、同组互斥、到期自清，三种刷新策略各有口径。规格：构造参数 max_stacks 为不小于 1 的整数，否则抛 ValueError；apply(name, duration, group, power, policy) 施加增益并返回当前层数；duration 必须为正有限数，group 必须是非空字符串，power 必须是数字且不能是 bool，policy 只接受 refresh、extend、stack；refresh 把到期时刻重置为 now 加 duration 且层数不变；extend 把到期时刻加上 duration 且层数不变；stack 层数加一并夹到 max_stacks，同时重置到期时刻；同名首次施加时层数为 1。同一 group 内只保留 power 最大的一条生效，power 相同时保留先施加的那条，落败方整条移除；tick(dt) 推进时间并清理到期条目，dt 不能为负；stacks(name) 返回层数，未知名称返回 0；remaining(name) 返回剩余时长，未生效返回 0.0；remove(name) 移除条目并返回是否存在；active() 按 power 降序、同 power 按施加序号返回生效名称；modifier() 返回 1.0 加 0.1 乘各生效条目层数之和。硬性能：十万次 tick 与 apply 混合调用总耗时不得超过 1.0 秒；到期清理只允许处理堆顶到期项，禁止每次 tick 遍历全部增益。"""

    def __init__(self, max_stacks):
        """构造"""
        raise NotImplementedError

    def apply(self, name, duration, group, power, policy):
        """施加增益"""
        raise NotImplementedError

    def tick(self, dt):
        """推进"""
        raise NotImplementedError

    def stacks(self, name):
        """层数"""
        raise NotImplementedError

    def remaining(self, name):
        """剩余时长"""
        raise NotImplementedError

    def remove(self, name):
        """移除"""
        raise NotImplementedError

    def active(self):
        """生效列表"""
        raise NotImplementedError

    def modifier(self):
        """加成系数"""
        raise NotImplementedError

