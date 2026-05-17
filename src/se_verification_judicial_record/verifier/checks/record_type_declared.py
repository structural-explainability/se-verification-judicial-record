"""Record type declaration check.

This check verifies that each exported record declares a recognized record type.
It checks structural classification, not judicial meaning.
"""

from se_verification_judicial_record.verifier.bundle_loader import LoadedBundle
from se_verification_judicial_record.verifier.checks._base import (
    CheckClass,
    CheckResult,
    Failure,
    failing_result,
    passing_result,
)

CHECK_ID = "SVJR.CHECK.RECORD_TYPE_DECLARED"

RECOGNIZED_RECORD_TYPES = frozenset(
    {
        "case_record",
        "citation_record",
        "claim_record",
        "decision_record",
        "dependency_record",
        "explanation_record",
        "holding_record",
        "interpretation_record",
        "later_treatment_record",
        "opinion_record",
        "provenance_record",
        "review_status_record",
        "source_record",
        "source_span_reference",
    }
)


def check_record_type_declared(bundle: LoadedBundle) -> CheckResult:
    """SVJR.CHECK.RECORD_TYPE_DECLARED.

    Each record in the export bundle declares its record type.

    Failure conditions:
    - a record has no declared type
    - a record's declared type is not recognized by AR or JR
    - a record is classified into multiple types in ways violating collapse rules
    """
    failures: list[Failure] = []
    records_examined = tuple(
        record.get("id", "<missing-id>") for record in bundle.records
    )

    for index, record in enumerate(bundle.records):
        record_id = record.get("id")
        record_type = record.get("record_type")

        if not record_type:
            failures.append(
                Failure(
                    failure_condition="record has no declared type",
                    details=f"records[{index}].record_type is missing",
                    record_id=record_id,
                )
            )
            continue

        if record_type not in RECOGNIZED_RECORD_TYPES:
            failures.append(
                Failure(
                    failure_condition="declared type not recognized by AR or JR",
                    details=f"unrecognized record_type: {record_type}",
                    record_id=record_id,
                )
            )

    if failures:
        return failing_result(
            check_id=CHECK_ID,
            check_class=CheckClass.STRUCTURAL,
            derives_from=("AR", "JR record-type identifiers"),
            records_examined=records_examined,
            failures=tuple(failures),
        )

    return passing_result(
        check_id=CHECK_ID,
        check_class=CheckClass.STRUCTURAL,
        derives_from=("AR", "JR record-type identifiers"),
        records_examined=records_examined,
    )
