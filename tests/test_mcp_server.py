
from pathlib import Path

from mcp_server.server import check_plan


FIXTURE_PATH = (
    Path(__file__).resolve().parents[1] / "fixtures" / "plan.json"
)


def test_mcp_check_plan_returns_missing_resource_addresses():
    result = check_plan(str(FIXTURE_PATH))

    assert result["success"] is False
    assert result["count"] == 3
    assert result["missing_resources"] == [
        "aws_lambda_function.mls_feed_sync",
        "aws_s3_bucket.listing_media",
        "aws_s3_bucket.scratch",
    ]


def test_mcp_check_plan_rejects_file_outside_project(tmp_path):
    outside_file = tmp_path / "outside-plan.json"
    outside_file.write_text(
        '{"resource_changes": []}',
        encoding="utf-8",
    )

    result = check_plan(str(outside_file))

    assert result["success"] is False
    assert result["error"] == (
        "Plan file must be inside the project directory."
    )
    assert result["missing_resources"] == []
