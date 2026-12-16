# Design Notes

## B2 — idempotency key

The cost-tag checker uses a stateless, deterministic idempotency approach.

**Exact idempotency key:** The Terraform resource address (`resource["address"]`) uniquely identifies each finding within a plan evaluation.

The checker:
- Processes only resources with create or update actions.
- Evaluates the effective tags consistently, preferring `tags_all` over `tags`.
- Uses a set of resource addresses to prevent duplicate findings.
- Sorts the resulting addresses before printing them.

No persistent database or external state is required. Running the checker repeatedly against an unchanged plan produces the same exit code and identical output without duplicate findings.

<!-- Your answer here -->

## B3 — MCP wrapper

## MCP wrapper

### Transport

The MCP server uses **STDIO transport** through the official MCP Python SDK. STDIO is suitable for local MCP clients because communication takes place through the process input and output streams without requiring a network endpoint.

### Tool access and restrictions

The server exposes one tool: `check_plan(plan_path)`.

- The tool accepts a path to a Terraform plan JSON file.
- The resolved file path must remain inside the project directory.
- Only regular `.json` files are accepted.
- Files larger than 5 MB are rejected.
- The tool does not execute shell commands, run Terraform, or make AWS API calls.

### Untrusted input

Both the supplied file path and the contents of the JSON file are treated as untrusted input.

The implementation resolves the supplied path before checking that it is inside the project directory. It validates the file type, size, JSON parsing, and basic Terraform plan structure before processing the plan.

Invalid paths, oversized files, malformed JSON, and invalid plan structures return an error response rather than being processed.

### Testing

The MCP tool is tested using the repository's local Terraform plan fixture. Tests verify that missing resource addresses are returned correctly and that a file outside the project directory is rejected. No live AWS credentials or AWS services are required.

<!-- Your answer here -->

## Any other decision with a non-obvious alternative

<!-- Your answer here -->
