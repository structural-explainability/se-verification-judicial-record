"""Tests for verifier bundle fixtures."""

import json
from pathlib import Path
from typing import Any

import pytest

from se_verification_judicial_record.utils.path_utils import repo_root
from se_verification_judicial_record.verifier.bundle_loader import load_bundle
from se_verification_judicial_record.verifier.check_runner import run_checks

FIXTURE_INDEX_PATH = Path("data/fixtures/bundles/index.json")


def _load_fixture_index() -> dict[str, Any]:
    """Load the bundle fixture index."""
    path = repo_root() / FIXTURE_INDEX_PATH
    return json.loads(path.read_text(encoding="utf-8"))


def _fixture_cases(kind: str) -> list[tuple[str, tuple[str, ...]]]:
    """Return fixture paths and expected failed checks for a fixture kind."""
    index = _load_fixture_index()

    return [
        (
            item["path"],
            tuple(item["expected_failed_checks"]),
        )
        for item in index[kind]
    ]


@pytest.mark.parametrize(
    ("bundle_path", "expected_failed_checks"),
    _fixture_cases("valid"),
)
def test_valid_bundle_fixtures_pass(
    bundle_path: str,
    expected_failed_checks: tuple[str, ...],
) -> None:
    """Valid bundle fixtures produce no failed checks."""
    bundle = load_bundle(repo_root() / bundle_path)
    results = run_checks(bundle)

    failed_checks = tuple(
        result.check_id for result in results if result.outcome == "fail"
    )

    assert expected_failed_checks == ()
    assert failed_checks == ()


@pytest.mark.parametrize(
    ("bundle_path", "expected_failed_checks"),
    _fixture_cases("invalid"),
)
def test_invalid_bundle_fixtures_fail_as_expected(
    bundle_path: str,
    expected_failed_checks: tuple[str, ...],
) -> None:
    """Invalid bundle fixtures fail with expected check identifiers."""
    bundle = load_bundle(repo_root() / bundle_path)
    results = run_checks(bundle)

    failed_checks = tuple(
        result.check_id for result in results if result.outcome == "fail"
    )

    assert set(failed_checks) == set(expected_failed_checks)
