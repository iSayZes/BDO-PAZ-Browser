"""Parses that several lookup index builders share while the indexes are built.

Ten builders read `itemenchant.dbss` and five read `characterstatic.dbss`. A
function marked `@shared_parse` runs once per payload inside a
`shared_parses()` block and gives every caller the same result. Outside a block
it runs on every call, so a preview never keeps a parsed table alive this way.
"""

from __future__ import annotations

import functools
import threading
from collections.abc import Callable, Iterator
from contextlib import contextmanager

# `results` of the open block: only the thread that builds the indexes shares.
_block = threading.local()


@contextmanager
def shared_parses() -> Iterator[None]:
    """Share the results of `@shared_parse` functions on this thread until the block ends."""
    outer = getattr(_block, "results", None)
    _block.results = {}
    try:
        yield
    finally:
        _block.results = outer


def shared_parse[**P, T](parse: Callable[P, T]) -> Callable[P, T]:
    """Run `parse` once per set of payloads in a `shared_parses()` block.

    Payloads count by identity, since hashing 200 MB would cost more than some
    parses. Callers must not change the result. An error is not kept.
    """

    @functools.wraps(parse)
    def shared(*args: P.args, **kwargs: P.kwargs) -> T:
        results: dict | None = getattr(_block, "results", None)
        if results is None or kwargs:
            return parse(*args, **kwargs)
        key = (parse, *map(id, args))
        if key not in results:
            # With its payloads, so that no other object can take their id.
            results[key] = (args, parse(*args, **kwargs))
        return results[key][1]

    return shared
