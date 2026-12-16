
import json
from pathlib import Path

from mcp.server.fastmcp import FastMCP
from scripts.cost_tag_check import find_missing_tags


mcp = FastMCP("haven-cost-tag-checker")

REPO_ROOT = Path(__file__).resolve().parents[1]
MAX_PLAN_SIZE_BYTES = 5 * 1024 * 1024


@mcp.tool()
def check_plan(plan_path: str) -> dict:
    """Check a Terraform plan JSON file for missing landlord_account_id tags."""

    try:
        path = Path(plan_path).expanduser().resolve(strict=True)
    except (OSError, RuntimeError):
        return {
            "success": False,
            "error": "Plan file does not exist or cannot be resolved.",
            "missing_resources": [],
        }

    if not path.is_relative_to(REPO_ROOT):
        return {
            "success": False,
            "error": "Plan file must be inside the project directory.",
            "missing_resources": [],
        }

    if not path.is_file() or path.suffix.lower() != ".json":
        return {
            "success": False,
            "error": "A regular JSON plan file is required.",
            "missing_resources": [],
        }

    try:
        if path.stat().st_size > MAX_PLAN_SIZE_BYTES:
            return {
                "success": False,
                "error": "Plan file exceeds the 5 MB size limit.",
                "missing_resources": [],
            }

        with path.open("r", encoding="utf-8") as plan_file:
            plan = json.load(plan_file)

    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        return {
            "success": False,
            "error": "Unable to read a valid JSON plan file.",
            "missing_resources": [],
        }

    if not isinstance(plan, dict) or not isinstance(
        plan.get("resource_changes", []), list
    ):
        return {
            "success": False,
            "error": "Invalid Terraform plan structure.",
            "missing_resources": [],
        }

    missing = find_missing_tags(plan)

    return {
        "success": not missing,
        "missing_resources": missing,
        "count": len(missing),
    }


if __name__ == "__main__":
    mcp.run(transport="stdio")
