
"""
Terraform cost-tagging check.

Checks taggable resources being created or updated and requires
a non-blank landlord_account_id in their effective tags.
"""

import json
import sys


def find_missing_tags(plan: dict) -> list[str]:
    """Return sorted, unique resource addresses missing landlord_account_id."""

    missing = set()

    for resource in plan.get("resource_changes", []):
        change = resource.get("change") or {}
        actions = change.get("actions", [])

        if not any(action in ("create", "update") for action in actions):
            continue

        after = change.get("after")

        if not isinstance(after, dict) or "tags" not in after:
            continue

        effective_tags = (
            after["tags_all"] if "tags_all" in after else after["tags"]
        )

        landlord_id = (
            effective_tags.get("landlord_account_id")
            if isinstance(effective_tags, dict)
            else None
        )

        if not isinstance(landlord_id, str) or not landlord_id.strip():
            missing.add(resource.get("address", "<unknown resource>"))

    return sorted(missing)


def check_plan(plan_path: str) -> int:
    """Return 0 for success, 1 for missing tags, and 2 for input errors."""

    try:
        with open(plan_path, "r", encoding="utf-8") as plan_file:
            plan = json.load(plan_file)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: Unable to read Terraform plan: {exc}", file=sys.stderr)
        return 2

    missing = find_missing_tags(plan)

    if missing:
        print("Resources missing landlord_account_id:")
        for address in missing:
            print(address)
        return 1

    print("All taggable resources have landlord_account_id.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(
            "Usage: python scripts/cost_tag_check.py <plan.json>",
            file=sys.stderr,
        )
        sys.exit(2)

    sys.exit(check_plan(sys.argv[1]))
