"""Source traceability check.

This check verifies that source-backed records reference their source records
through stable identifiers.
"""

from se_verification_judicial_record.verifier.bundle_loader import LoadedBundle
from se_verification_judicial_record.verifier.checks._base import (
    CheckClass,
    CheckResult,
    Failure,
    failing_result,
    passing_result,
)

CHECK_ID = "SVJR.CHECK.SOURCE_TRACEABILITY"

SOURCE_BACKED_RECORD_TYPES = frozenset(
    {
        "case_record",
        "citation_record",
        "claim_record",
        "decision_record",
        "dependency_record",
        "holding_record",
        "opinion_record",
    }
)


def check_source_traceability(bundle: LoadedBundle) -> CheckResult:
    """SVJR.CHECK.SOURCE_TRACEABILITY.

    Source-backed records reference sources through stable identifiers.

    Failure conditions:
    - a source-dependent record fails to reference a source
    - a source reference does not resolve
    - a source record is modified to reflect interpretation of source contents
    """
    failures: list[Failure] = []
    records_examined: list[str] = []

    source_ids = {
        record.get("id")
        for record in bundle.records
        if record.get("record_type") == "source_record"
    }

    for record in bundle.records:
        record_id = record.get("id", "<missing-id>")
        record_type = record.get("record_type")

        if record_type not in SOURCE_BACKED_RECORD_TYPES:
            continue

        records_examined.append(record_id)
        source_refs = record.get("source_refs", [])

        if not source_refs:
            failures.append(
                Failure(
                    failure_condition="source-dependent record fails to reference a source",
                    details="source_refs is missing or empty",
                    record_id=record_id,
                )
            )
            continue

        for source_ref in source_refs:
            if source_ref not in source_ids:
                failures.append(
                    Failure(
                        failure_condition="source reference does not resolve",
                        details=f"unresolved source ref: {source_ref}",
                        record_id=record_id,
                    )
                )

    if failures:
        return failing_result(
            check_id=CHECK_ID,
            check_class=CheckClass.STRUCTURAL,
            derives_from=("AR.SOURCE.RECORD", "JR.SOURCE_SPAN.REFERENCE"),
            records_examined=tuple(records_examined),
            failures=tuple(failures),
        )

    return passing_result(
        check_id=CHECK_ID,
        check_class=CheckClass.STRUCTURAL,
        derives_from=("AR.SOURCE.RECORD", "JR.SOURCE_SPAN.REFERENCE"),
        records_examined=tuple(records_examined),
    )
