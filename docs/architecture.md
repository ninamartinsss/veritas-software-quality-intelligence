# Requirements and architecture decisions

- R1: Read JUnit testcase records, including nested suites; reject invalid durations.
- R2: Report pass, failure, error and skip counts. Exclude skipped cases from the pass-rate denominator; empty execution fails the gate. Errors always block the gate.
- R3: Produce JSON and a nonzero exit status on a failed gate.
- R4: Optionally persist immutable run snapshots in PostgreSQL with parameterized SQL.
- R5: Render the report in a typed browser dashboard without interpreting test names as HTML.

## ADR-001: Batch CLI rather than web API
A CI job is the natural execution boundary. Python standard-library parsing avoids a server dependency. JSON decouples the dashboard from ingestion. Trade-off: no live updates or authentication.

## ADR-002: PostgreSQL JSONB snapshots
Keep reports intact for historical analysis, with a timestamp index. Trade-off: no normalized per-test history yet. Database credentials come from environment variables.

## ADR-003: Explicit quality gate
Use actual testcase records instead of suite aggregate attributes to avoid double counting nested suites. Skips are not passes. The gate measures test results, not code coverage or overall software quality.

## Verification mapping
R1/R2: unit tests for nested suites, statuses, empty reports, invalid duration and threshold. R3: CLI smoke checks. R4: requires a live PostgreSQL integration test. R5: TypeScript compiler; browser rendering requires manual smoke testing.
