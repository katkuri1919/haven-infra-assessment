
from pathlib import Path

from scripts.cost_tag_check import check_plan


FIXTURE_PATH = (
    Path(__file__).resolve().parents[1]
    / "fixtures"
    / "plan.json"
)


def test_cost_tag_check_identifies_missing_landlord_tags(capsys):
    result = check_plan(str(FIXTURE_PATH))

    output = capsys.readouterr().out

    assert result == 1
    assert "aws_s3_bucket.listing_media" in output
    assert "aws_lambda_function.mls_feed_sync" in output
    assert "aws_s3_bucket.scratch" in output

    # Resources that should not fail.
    assert "aws_lambda_function.report_worker" not in output
    assert "aws_s3_bucket.audit_logs" not in output
    assert "listing_media_archive" not in output
    assert "legacy_exporter" not in output
    assert "aws_lambda_function.notifier" not in output


def test_cost_tag_check_is_idempotent(capsys):
    first_result = check_plan(str(FIXTURE_PATH))
    first_output = capsys.readouterr().out

    second_result = check_plan(str(FIXTURE_PATH))
    second_output = capsys.readouterr().out

    assert first_result == second_result
    assert first_output == second_output

    assert first_output.count("aws_s3_bucket.listing_media") == 1
    assert first_output.count("aws_lambda_function.mls_feed_sync") == 1
    assert first_output.count("aws_s3_bucket.scratch") == 1
