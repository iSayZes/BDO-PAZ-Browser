"""`_common/shared_parse.py`: one parse per payload inside a block, one per call outside it."""
from __future__ import annotations

import threading

import pytest

from _common.lookup_builders import IndexSpec, build_indexes
from _common.lookup_index import IndexKind
from _common.shared_parse import shared_parse, shared_parses

_calls: list[tuple[bytes, ...]] = []


@shared_parse
def _parse(*payloads: bytes) -> list[int]:
    _calls.append(payloads)
    if payloads[0] == b"bad":
        raise ValueError("does not parse")
    return [len(payload) for payload in payloads]


@pytest.fixture(autouse=True)
def _no_calls() -> None:
    _calls.clear()


def test_a_block_parses_each_set_of_payloads_once() -> None:
    first, second = b"first", b"second"

    with shared_parses():
        assert _parse(first) is _parse(first)
        assert _parse(first, second) == [5, 6]
        assert _parse(second) == [6]

    assert _calls == [(first,), (first, second), (second,)]


def test_nothing_is_kept_outside_a_block() -> None:
    payload = b"payload"
    with shared_parses():
        _parse(payload)

    _parse(payload)
    _parse(payload)

    assert len(_calls) == 3


def test_payloads_that_only_live_for_the_call_do_not_mix() -> None:
    with shared_parses():
        assert [_parse(bytes(size)) for size in range(1, 50)] == [[size] for size in range(1, 50)]


def test_an_error_reaches_every_caller() -> None:
    bad = b"bad"
    with shared_parses():
        for _ in range(2):
            with pytest.raises(ValueError):
                _parse(bad)


def test_another_thread_does_not_share_the_block() -> None:
    payload = b"payload"
    with shared_parses():
        _parse(payload)
        thread = threading.Thread(target=_parse, args=(payload,))
        thread.start()
        thread.join()

    assert len(_calls) == 2


def test_index_builders_share_the_parse_of_their_source() -> None:
    specs = tuple(
        IndexSpec(kind, ("table",), lambda data: dict(enumerate(_parse(data))))
        for kind in (IndexKind.ITEM_ICON, IndexKind.QUEST_ICON)
    )

    indexes = build_indexes({"table": b"rows"}.get, lambda _: False, specs)

    assert indexes == {"item_icon": {0: 4}, "quest_icon": {0: 4}}
    assert len(_calls) == 1
