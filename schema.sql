CREATE TABLE IF NOT EXISTS quality_runs (
 id uuid PRIMARY KEY,
 created_at timestamptz NOT NULL DEFAULT now(),
 report jsonb NOT NULL CHECK (jsonb_typeof(report) = 'object')
);
CREATE INDEX IF NOT EXISTS quality_runs_created_idx ON quality_runs(created_at DESC);
