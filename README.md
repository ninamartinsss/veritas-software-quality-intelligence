# VERITAS — Software Quality Intelligence

A small CI-oriented quality reporting tool that converts JUnit XML into a JSON report and a TypeScript dashboard. Optional PostgreSQL persistence stores historical snapshots. This is a portfolio MVP, not a comprehensive quality or coverage platform.

## Architecture

`JUnit XML → Python CLI → JSON → TypeScript dashboard`

The CLI optionally writes the same report to PostgreSQL. GitHub Actions runs unit tests, compiles the dashboard and uploads a sample report.

## Quick start

Requires Python 3.11+ and Node.js 22+.

```sh
npm install
npm run build
python veritas.py examples/junit.xml --minimum 60
python -m http.server 8000 --directory web
```

Open http://localhost:8000. The sample contains two passing tests, one failure and one skip; the 60% threshold intentionally allows this demonstration to pass. The default threshold is 95%. Exit status 1 indicates a failed quality gate. Malformed input raises an error.

## PostgreSQL (optional)

Set `POSTGRES_PASSWORD` in your shell, then run `docker compose up -d`. Install `pip install -r requirements.txt` and set `DATABASE_URL` to a PostgreSQL connection URI using your own password. Run `python veritas.py examples/junit.xml --minimum 60 --persist`. The initialization SQL runs on a fresh database volume. No credentials are committed.

## Tests

```sh
python -m unittest discover -s tests -v
npm run build
```

See [requirements and ADRs](docs/architecture.md). Limitations: trusted local XML inputs only, no coverage ingestion, no historical dashboard, no authentication, no browser automation. The database path requires a running PostgreSQL instance.

MIT license.
