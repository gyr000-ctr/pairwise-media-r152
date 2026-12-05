import math
import time

import pytest

import q25_cbt_threat
from q25_cbt_threat import ThreatTable

import heapq


def _raises(fn, exc=ValueError):
    try:
        fn()
    except exc:
        return True
    return False


def _t():
    return ThreatTable()


def _run(fn):
    return fn(_t())


def _under(fn, limit):
    t = time.perf_counter()
    fn()
    return time.perf_counter() - t < limit


def _bench():
    t = ThreatTable()
    for i in range(100000):
        t.add("s%d" % (i % 20000), float(i % 17))
    for _ in range(10000):
        t.top(5)


CASES = [
    ("empty_total", lambda: _t().total() == 0.0),
    ("empty_top", lambda: _t().top(3) == []),
    ("add", lambda: _t().add('a', 5.0) == 5.0),
    ("duplicate", lambda: _run(lambda t: (t.add('a', 5.0), t.add('a', 2.0))[1]) == 7.0),
    ("get_unknown", lambda: _t().get('z') == 0.0),
    ("decay", lambda: _run(lambda t: (t.add('a', 10.0), t.decay(0.5), t.get('a'))[2]) == 5.0),
    ("total", lambda: _run(lambda t: (t.add('a', 3.0), t.add('b', 4.0), t.total())[2]) == 7.0),
    ("top_order", lambda: _run(lambda t: (t.add('a', 1.0), t.add('b', 3.0), t.add('c', 3.0), [x[0] for x in t.top(2)])[3]) == ['b', 'c']),
    ("top_values", lambda: _run(lambda t: (t.add('a', 1.0), t.add('b', 3.0), t.top(1))[2]) == [('b', 3.0)]),
    ("top_zero", lambda: _run(lambda t: (t.add('a', 1.0), t.top(0))[1]) == []),
    ("top_huge", lambda: _run(lambda t: (t.add('a', 1.0), len(t.top(99)))[1]) == 1),
    ("negative", lambda: _run(lambda t: (t.add('a', 1.0), _raises(lambda: t.add('b', -1.0)))[1])),
    ("nan", lambda: _run(lambda t: (t.add('a', 1.0), _raises(lambda: t.add('b', math.nan)))[1])),
    ("bad_k", lambda: _run(lambda t: (t.add('a', 1.0), _raises(lambda: t.top(-1)))[1])),
    ("perf_10k_top", lambda: _under(_bench, 1.5)),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
