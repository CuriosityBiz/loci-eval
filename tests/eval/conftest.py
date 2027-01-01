"""Guards for the eval tests that need artifacts this repository does not carry.

Two groups in this tree were written inside mem-core, where the checkouts and
the private corpora they read were on disk. Neither artifact is committed here
(``eval/data/`` is git-ignored and the corpora are private), so the guards
below skip exactly those tests instead of failing the offline gate:

* ``eval_test_run_lmes_temporal.py`` reads ``eval/data/lmes_temporal_corpus.json``,
  the private long-history corpus of the temporal slice (plan 2026-12-30 §9).
* ``eval_test_qa_build.py::test_git_pinned_source_reads_the_pin`` reads
  mem-core's own commit ``8bfe6f6`` out of the enclosing git checkout, so it
  only holds inside mem-core — this repository's history is the filtered eval
  history.

Everything else in ``tests/eval`` runs offline: no network, no model call and no
container.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LMES_CORPUS = ROOT / "eval" / "data" / "lmes_temporal_corpus.json"

#: The module whose every test reads the private temporal corpus.
LMES_MODULE = "eval_test_run_lmes_temporal.py"

#: The one test that reads a mem-core commit out of the enclosing checkout.
GIT_PIN_TEST = "eval_test_qa_build.py::test_git_pinned_source_reads_the_pin"

MISSING_CORPUS = (
    "the private lmes-temporal corpus (eval/data/lmes_temporal_corpus.json) is "
    "not in this repository"
)


def _has_commit(rev: str) -> bool:
    """Return whether *rev* is a commit of the enclosing checkout."""
    try:
        completed = subprocess.run(
            ["git", "-C", str(ROOT), "cat-file", "-e", f"{rev}^{{commit}}"],
            capture_output=True,
            timeout=30,
        )
    except OSError, subprocess.SubprocessError:
        return False
    return completed.returncode == 0


def pytest_collection_modifyitems(config: object, items: list[object]) -> None:
    """Skip the tests whose inputs are not in this repository."""
    import pytest

    reasons: dict[str, str] = {}
    if not LMES_CORPUS.exists():
        reasons[LMES_MODULE] = MISSING_CORPUS

    if not _has_commit("8bfe6f6") and not _has_commit("e06875f"):
        reasons[GIT_PIN_TEST] = (
            "the pinned checkout under test is mem-core's; commit 8bfe6f6 is not "
            "in this repository's history"
        )

    if not reasons:
        return

    for item in items:
        nodeid = getattr(item, "nodeid", "")
        for suffix, reason in reasons.items():
            if nodeid.endswith(suffix) or suffix in nodeid:
                marker = pytest.mark.skip(reason=reason)
                item.add_marker(marker)  # type: ignore[attr-defined]
                break
