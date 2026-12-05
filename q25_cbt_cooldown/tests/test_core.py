import math
import time

import pytest

import q25_cbt_cooldown
from q25_cbt_cooldown import CooldownScheduler

def _raises(fn, exc=ValueError):
    try:
        fn()
    except exc:
        return True
    return False


def _s():
    return CooldownScheduler({"fire": (1.0, 1), "dash": (2.0, 2)})


def _run(fn):
    return fn(_s())


def _under(fn, limit):
    t = time.perf_counter()
    fn()
    return time.perf_counter() - t < limit


def _bench():
    s = CooldownScheduler({("k%d" % i): (0.01, 1) for i in range(4000)})
    for i in range(150000):
        s.cast("k%d" % (i % 4000), i * 0.00002)
        s.ready("k%d" % (i % 4000), i * 0.00002)


CASES = [
    ("initial_ready", lambda: _s().ready('fire', 0.0) == 1),
    ("cast_once", lambda: _s().cast('fire', 0.0) is True),
    ("spent", lambda: _run(lambda s: (s.cast('fire', 0.0), s.ready('fire', 0.0))[1]) == 0),
    ("recharge", lambda: _run(lambda s: (s.cast('fire', 0.0), s.ready('fire', 0.99), s.ready('fire', 1.0))[2]) == 1),
    ("two_charges", lambda: _run(lambda s: (s.cast('dash', 0.0), s.cast('dash', 0.1), s.ready('dash', 0.1))[2]) == 0),
    ("two_recharge", lambda: _run(lambda s: (s.cast('dash', 0.0), s.cast('dash', 0.1), s.ready('dash', 2.0))[2]) == 1),
    ("next_none", lambda: _s().next_ready(0.0) is None),
    ("next_time", lambda: _run(lambda s: (s.cast('fire', 0.0), abs(s.next_ready(0.0) - 1.0) < 1e-9)[1])),
    ("unknown", lambda: _run(lambda s: (s.ready('fire', 0.0), _raises(lambda: s.cast('nope', 0.0)))[1])),
    ("negative_now", lambda: _run(lambda s: (s.ready('fire', 0.0), _raises(lambda: s.cast('fire', -1.0)))[1])),
    ("nan_now", lambda: _run(lambda s: (s.ready('fire', 0.0), _raises(lambda: s.cast('fire', math.nan)))[1])),
    ("bool_now", lambda: _run(lambda s: (s.ready('fire', 0.0), _raises(lambda: s.cast('fire', True)))[1])),
    ("bad_spec", lambda: (_s(), _raises(lambda: CooldownScheduler({'x': (0.0, 1)})))[1]),
    ("bad_charges", lambda: (_s(), _raises(lambda: CooldownScheduler({'x': (1.0, 0)})))[1]),
    ("perf_150k", lambda: _under(_bench, 1.5)),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
