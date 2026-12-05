import math

import pytest

import q25_cbt_damage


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
    return q25_cbt_damage.DamageLayers(100.0)

CASES = [
    ("add_shield", lambda: isinstance(_d().add_shield(50.0), int)),
    ("hit_shape", lambda: len(_d().hit(10.0, 0.0, 0.0, 'physical')) == 2),
    ("plain", lambda: (_d().hit(30.0, 0.0, 0.0, 'physical')[0], _d().hp())[1] == 70.0),
    ("flat", lambda: (_d().hit(30.0, 10.0, 0.0, 'physical')[0] == 20.0)),
    ("pct", lambda: (_d().hit(100.0, 0.0, 0.5, 'physical')[0] == 50.0)),
    ("flat_then_pct", lambda: (_d().hit(100.0, 20.0, 0.5, 'physical')[0] == 40.0)),
    ("shield_full", lambda: (_d().add_shield(50.0), _d().hit(30.0, 0.0, 0.0, 'physical'))[1] == (0.0, 30.0)),
    ("shield_partial", lambda: (_d().add_shield(10.0), _d().hit(30.0, 0.0, 0.0, 'physical'))[1] == (20.0, 10.0)),
    ("fifo", lambda: (_d().add_shield(10.0), _d().add_shield(20.0), _d().hit(15.0, 0.0, 0.0, 'physical'), _d().layers())[3] == 1),
    ("invariant", lambda: (_d().add_shield(30.0), _d().add_shield(40.0), _d().hit(50.0, 0.0, 0.0, 'physical'), abs(_d().shields_total() + _d().absorbed() - 70.0) < 1e-9)[3]),
    ("true_bypass", lambda: (_d().add_shield(100.0), _d().hit(50.0, 0.0, 0.9, 'true'))[1] == (50.0, 0.0)),
    ("element_ignores_flat", lambda: (_d().hit(30.0, 10.0, 0.0, 'element')[0] == 30.0)),
    ("bad_channel", lambda: (_d().hit(1.0, 0.0, 0.0, 'physical'), _raises(lambda: _d().hit(1.0, 0.0, 0.0, 'holy')))[1]),
    ("bad_pct", lambda: (_d().hit(1.0, 0.0, 0.0, 'physical'), _raises(lambda: _d().hit(1.0, 0.0, 1.5, 'physical')))[1]),
    ("perf_200k", lambda: _under(lambda: ([_d().add_shield(1.0) for _ in range(2000)] and [_d().hit(5.0, 0.0, 0.1, 'physical') for _ in range(200000)]), 1.5)),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
