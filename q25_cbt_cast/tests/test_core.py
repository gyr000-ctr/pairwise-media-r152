import math

import pytest

import q25_cbt_cast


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
    return q25_cbt_cast.CastFSM(2.0, 0.5)

CASES = [
    ("start", lambda: isinstance(_d().start(0.0, 2.0, False), str)),
    ("start_state", lambda: (_d().start(0.0, 2.0, False), _d().state(0.0))[1] == 'casting'),
    ("idle_default", lambda: _d().state(0.0) == 'idle'),
    ("done_after", lambda: (_d().start(0.0, 1.0, False), _d().state(1.0))[1] == 'done'),
    ("remaining", lambda: (_d().start(0.0, 2.0, False), abs(_d().remaining(0.5) - 1.5) < 1e-9)[1]),
    ("push_amount", lambda: (_d().start(0.0, 2.0, False), _d().push(0.1, 0.5))[1] == 0.5),
    ("push_capped", lambda: (_d().start(0.0, 1.0, False), _d().push(0.0, 5.0))[1] <= 2.0),
    ("push_delays", lambda: (_d().start(0.0, 1.0, False), _d().push(0.0, 0.5), _d().state(1.2))[2] == 'casting'),
    ("push_only_casting", lambda: _d().push(0.0, 1.0) == 0.0),
    ("interrupt", lambda: (_d().start(0.0, 2.0, False), _d().interrupt(0.5))[1] is True),
    ("interrupt_twice", lambda: (_d().start(0.0, 2.0, False), _d().interrupt(0.5), _d().interrupt(0.6))[2] is False),
    ("channel_events", lambda: (_d().start(0.0, 2.0, True), len(_d().drain_events(1.0)) >= 1)[1]),
    ("events_only_once", lambda: (_d().start(0.0, 2.0, True), _d().drain_events(1.0), _d().drain_events(1.0) == [])[2]),
    ("bad_channel", lambda: (_d().start(0.0, 1.0, False), _raises(lambda: _d().start(0.0, 1.0, 1)))[1]),
    ("perf_200k", lambda: _under(lambda: ([_d().start(0.0, 100.0, False)] and [(_d().state(i * 0.0001), _d().remaining(i * 0.0001)) for i in range(200000)]), 0.6)),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
