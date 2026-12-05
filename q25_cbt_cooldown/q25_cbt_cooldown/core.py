"""技能冷却调度器（初始未实现，仅标准库）。"""


class CooldownScheduler:
    """技能冷却调度器"""

    def __init__(self, specs):
        """specs: 技能名 -> (冷却秒数, 充能数)"""
        raise NotImplementedError

    def cast(self, name, now):
        """在 now 时刻尝试施放，返回是否成功"""
        raise NotImplementedError

    def ready(self, name, now):
        """now 时刻可用充能数"""
        raise NotImplementedError

    def next_ready(self, now):
        """最近一次充能完成时刻，无待充能返回 None"""
        raise NotImplementedError
