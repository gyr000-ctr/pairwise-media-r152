"""施法必须是一个显式状态机，而不是若干互斥布尔位的拼接；引导还要按时间补发脉冲事件。规格：构造参数 max_push 为非负有限数，tick_interval 为正有限数，否则抛 ValueError；start(now, duration, channel) 只能从 idle 或已完成态进入，duration 必须为正有限数，channel 必须为布尔，进入后状态为 casting"""


class CastFSM:
    """施法必须是一个显式状态机，而不是若干互斥布尔位的拼接；引导还要按时间补发脉冲事件。规格：构造参数 max_push 为非负有限数，tick_interval 为正有限数，否则抛 ValueError；start(now, duration, channel) 只能从 idle 或已完成态进入，duration 必须为正有限数，channel 必须为布尔，进入后状态为 casting"""

    def __init__(self, max_push, tick_interval):
        """构造"""
        raise NotImplementedError

    def start(self, now, duration, channel):
        """开始施法"""
        raise NotImplementedError

    def push(self, now, amount):
        """推条"""
        raise NotImplementedError

    def interrupt(self, now):
        """打断"""
        raise NotImplementedError

    def state(self, now):
        """状态"""
        raise NotImplementedError

    def remaining(self, now):
        """剩余"""
        raise NotImplementedError

    def drain_events(self, now):
        """取脉冲事件"""
        raise NotImplementedError

