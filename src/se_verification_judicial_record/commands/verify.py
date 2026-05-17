"""Verify command."""

import argparse
from pathlib import Path

from se_verification_judicial_record.verifier.bundle_loader import load_bundle
from se_verification_judicial_record.verifier.check_runner import run_all_checks
from se_verification_judicial_record.verifier.report_writer import (
    build_report,
    write_report,
)


def verify_main() -> int:
    """Entry point for the `se-verify` command."""
    parser = argparse.ArgumentParser(
        description="Verify a judicial record export bundle.",
    )
    parser.add_argument(
        "bundle",
        type=Path,
        help="Path to the JSON export bundle to verify.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Path to write the verification report. Defaults to "
        "data/reports/verification-report-<bundle_id>.json next to the bundle.",
    )
    args = parser.parse_args()

    bundle = load_bundle(args.bundle)
    results = run_all_checks(bundle)
    report = build_report(bundle, results)

    output_path = args.output or _default_output_path(args.bundle, bundle.bundle_id)
    write_report(report, output_path)

    summary = report["summary"]
    print(
        f"Ran {summary['checks_run']} checks: "
        f"{summary['checks_passed']} passed, "
        f"{summary['checks_failed']} failed, "
        f"{summary['checks_inapplicable']} inapplicable.",
    )
    print(f"Report written to {output_path}")

    return 0 if summary["checks_failed"] == 0 else 1


def _default_output_path(bundle_path: Path, bundle_id: str | None) -> Path:
    """Compute a default output path for the verification report."""
    safe_id = (bundle_id or "unknown").replace(":", "-").replace("/", "-")
    reports_dir = bundle_path.parent.parent / "reports"
    return reports_dir / f"verification-report-{safe_id}.json"
