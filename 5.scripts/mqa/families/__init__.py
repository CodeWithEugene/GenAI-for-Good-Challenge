"""Family registry. Each module handles one source family; generic is the fallback."""
import importlib
import pkgutil
import sys
from functools import lru_cache

from ..core import Question, Retrieval, Sources


@lru_cache(maxsize=1)
def _modules():
    mods = []
    for info in pkgutil.iter_modules(__path__):
        if info.name != "generic" and not info.name.startswith("_"):
            try:
                mods.append(importlib.import_module(f"{__name__}.{info.name}"))
            except Exception as e:  # noqa: BLE001 - one broken toolkit must not take the others down
                print(f"WARNING: family {info.name} failed to import: {e}", file=sys.stderr)
    return mods


def find(q: Question):
    for mod in _modules():
        if mod.match(q):
            return mod
    return importlib.import_module(f"{__name__}.generic")


def retrieve(q: Question) -> Retrieval:
    mod = find(q)
    R = Retrieval(family=mod.__name__.rsplit(".", 1)[-1])
    mod.retrieve(q, Sources(q.source_ids), R)
    return R
