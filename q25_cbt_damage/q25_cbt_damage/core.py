"""战斗结算是一条分层管线：先扣护甲，再乘百分比减伤，最后按入队顺序吃掉护盾，溢出才落到生命。规格：构造参数 hp 为非负有限数；add_shield(amount) 压入一层护盾并返回当前层数，amount 必须为非负有限数；hit(raw, flat, pct, channel) 返回 (实际扣血, 本层被护盾吸收量)，两层数值都不得为负。通道规则：physical 先减 flat 再乘 (1-pct)；element 只乘 (1-pct)；true 两者都不吃。flat 必须非负，pct 必须落在 [0,1]，raw 必须非负有限，channel 只接受三种取值否则抛 ValueError。护盾按加入顺序消耗，一层被部分吃穿后队首保留残余量；生命扣到零为止不再下滑。shields_total() 返回全部护盾剩余之和，absorbed() 返回历史累计吸收量，layers() 返回未耗尽层数，hp() 返回当前生命。不变量：任意时刻 shields_total() 加上 absorbed() 必须等于历史注入总量，两次读数不得互相打架。硬性能：注入两千层护盾后连续结算二十万次，总耗时不得超过 1.5 秒；每次结算只允许触碰队首一层，禁止复制或从头扫描护盾队列。"""


class DamageLayers:
    """战斗结算是一条分层管线：先扣护甲，再乘百分比减伤，最后按入队顺序吃掉护盾，溢出才落到生命。规格：构造参数 hp 为非负有限数；add_shield(amount) 压入一层护盾并返回当前层数，amount 必须为非负有限数；hit(raw, flat, pct, channel) 返回 (实际扣血, 本层被护盾吸收量)，两层数值都不得为负。通道规则：physical 先减 flat 再乘 (1-pct)；element 只乘 (1-pct)；true 两者都不吃。flat 必须非负，pct 必须落在 [0,1]，raw 必须非负有限，channel 只接受三种取值否则抛 ValueError。护盾按加入顺序消耗，一层被部分吃穿后队首保留残余量；生命扣到零为止不再下滑。shields_total() 返回全部护盾剩余之和，absorbed() 返回历史累计吸收量，layers() 返回未耗尽层数，hp() 返回当前生命。不变量：任意时刻 shields_total() 加上 absorbed() 必须等于历史注入总量，两次读数不得互相打架。硬性能：注入两千层护盾后连续结算二十万次，总耗时不得超过 1.5 秒；每次结算只允许触碰队首一层，禁止复制或从头扫描护盾队列。"""

    def __init__(self, hp):
        """构造"""
        raise NotImplementedError

    def add_shield(self, amount):
        """压入护盾"""
        raise NotImplementedError

    def hit(self, raw, flat, pct, channel):
        """结算"""
        raise NotImplementedError

    def shields_total(self):
        """护盾剩余"""
        raise NotImplementedError

    def absorbed(self):
        """累计吸收"""
        raise NotImplementedError

    def layers(self):
        """剩余层数"""
        raise NotImplementedError

    def hp(self):
        """当前生命"""
        raise NotImplementedError

