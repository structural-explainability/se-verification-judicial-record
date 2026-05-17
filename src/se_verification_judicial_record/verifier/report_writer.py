"""Produce verification reports.

The report writer takes a bundle and check results and produces a JSON
verification report conforming to REPORT_FORMAT.md.
"""

from collections.abc import Sequence
from datetime import UTC, datetime
import json
from pathlib import Path
from typing import Any
import uuid

from se_verification_judicial_record._version import __version__
from se_verification_judicial_record.verifier.bundle_loader import LoadedBundle
from se_verification_judicial_record.verifier.check_runner import summarize_results
from se_verification_judicial_record.verifier.checks._base import (
    CheckResult,
    Failure,
)

REPORT_SCHEMA = "se-verification-judicial-record-report-1"
VERIFIER_ID = "se-verification-judicial-record"


def build_report(
    bundle: LoadedBundle,
    results: Sequence[CheckResult],
    report_id: str | None = None,
    generated_at: datetime | None = None,
) -> dict[str, Any]:
    """Build a verification report dictionary from check results."""
    report_id = report_id or f"svjr-report:{uuid.uuid4()}"
    generated_at = generated_at or datetime.now(UTC)

    return {
        "schema": REPORT_SCHEMA,
        "report_id": report_id,
        "generated_at": generated_at.isoformat(),
        "verifier": {
            "id": VERIFIER_ID,
            "version": __version__,
        },
        "verified_bundle": {
            "bundle_id": bundle.bundle_id,
            "bundle_schema": bundle.schema,
            "bundle_versions": bundle.versions,
        },
        "summary": summarize_results(results),
        "results": [_result_to_dict(r) for r in results],
    }


def write_report(report: dict[str, Any], path: Path) -> None:
    """Write a verification report to a JSON file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
        f.write("\n")


def _result_to_dict(result: CheckResult) -> dict[str, Any]:
    """Convert a CheckResult to its JSON-serializable form."""
    return {
        "check_id": result.check_id,
        "check_class": result.check_class.value,
        "derives_from": list(result.derives_from),
        "outcome": result.outcome.value,
        "records_examined": list(result.records_examined),
        "failures": [_failure_to_dict(f) for f in result.failures],
    }


def _failure_to_dict(failure: Failure) -> dict[str, Any]:
    """Convert a Failure to its JSON-serializable form."""
    out: dict[str, Any] = {
        "failure_condition": failure.failure_condition,
        "record_id": failure.record_id,
        "records_involved": list(failure.records_involved),
    }
    if failure.details is not None:
        out["details"] = failure.details
    return out
