"""仇恨表懒删除堆（初始未实现，仅标准库）。"""


class ThreatTable:
    """仇恨表懒删除堆"""

    def __init__(self):
        """空仇恨表"""
        raise NotImplementedError

    def add(self, source, amount):
        """为来源增加仇恨并返回其新值"""
        raise NotImplementedError

    def decay(self, factor):
        """全表乘以衰减系数"""
        raise NotImplementedError

    def get(self, source):
        """读取来源仇恨，未知来源为 0"""
        raise NotImplementedError

    def total(self):
        """全表仇恨总和"""
        raise NotImplementedError

    def top(self, k):
        """按仇恨降序返回前 k 个 (来源, 仇恨)"""
        raise NotImplementedError
