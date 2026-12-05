import math

import pytest

import q25_cbt_status


def _raises(fn):
    try:
        fn()
    except Exception:
        return True
    return False


def _under(fn, limit):
    import time
    t0 = time.perf_counter()
    fn()
    return (time.perf_counter() - t0) <= limit


def _d():
    return q25_cbt_status.StatusStack(3)

CASES = [
    ("apply", lambda: isinstance(_d().apply('burn', 3.0, 'dot', 1, 'stack'), int)),
    ("active_one", lambda: (_d().apply('burn', 3.0, 'dot', 1, 'stack'), _d().active() == ['burn'])[1]),
    ("active_empty", lambda: _d().active() == []),
    ("stack_caps", lambda: (_d().apply('burn', 3.0, 'dot', 1, 'stack'), _d().apply('burn', 3.0, 'dot', 1, 'stack'), _d().stacks('burn'))[2] == 2),
    ("stack_limit", lambda: ([_d().apply('burn', 3.0, 'dot', 1, 'stack') for _ in range(8)], _d().stacks('burn'))[1] == 3),
    ("refresh_extends_time", lambda: (_d().apply('burn', 3.0, 'dot', 1, 'refresh'), _d().tick(2.0), _d().apply('burn', 3.0, 'dot', 1, 'refresh'), _d().remaining('burn'))[3] >= 2.9 - 1e-9),
    ("extend_adds", lambda: (_d().apply('burn', 3.0, 'dot', 1, 'extend'), _d().apply('burn', 3.0, 'dot', 1, 'extend'), _d().remaining('burn') >= 5.9 - 1e-9)[2]),
    ("group_exclusive", lambda: (_d().apply('weak', 3.0, 'cc', 1, 'stack'), _d().apply('stun', 3.0, 'cc', 5, 'stack'), _d().active())[2] == ['stun']),
    ("group_tie_first", lambda: (_d().apply('weak', 3.0, 'cc', 1, 'stack'), _d().apply('slow', 3.0, 'cc', 1, 'stack'), _d().active())[2] == ['weak']),
    ("tick_expires", lambda: (_d().apply('burn', 1.0, 'dot', 1, 'stack'), _d().tick(1.0), _d().active())[2] == []),
    ("modifier", lambda: (_d().apply('burn', 3.0, 'dot', 1, 'stack'), _d().apply('burn', 3.0, 'dot', 1, 'stack'), abs(_d().modifier() - 1.2) < 1e-9)[2]),
    ("remove", lambda: (_d().apply('burn', 3.0, 'dot', 1, 'stack'), _d().remove('burn'), _d().active())[2] == []),
    ("bad_policy", lambda: (_d().apply('burn', 3.0, 'dot', 1, 'stack'), _raises(lambda: _d().apply('x', 3.0, 'g', 1, 'reset')))[1]),
    ("bad_duration", lambda: (_d().apply('burn', 3.0, 'dot', 1, 'stack'), _raises(lambda: _d().apply('x', 0.0, 'g', 1, 'stack')))[1]),
    ("perf_100k", lambda: _under(lambda: [(_d().apply('s%d' % (i % 50), 2.0, 'g%d' % (i % 9), i % 4, 'stack'), _d().tick(0.001)) for i in range(100000)], 1.0)),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
