CREATE TABLE IF NOT EXISTS newsletter_request (
  email TEXT PRIMARY KEY NOT NULL,
  consent_version TEXT NOT NULL,
  requested_at INTEGER NOT NULL,
  withdrawal_hash TEXT NOT NULL UNIQUE,
  expires_at INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS newsletter_request_expires ON newsletter_request(expires_at);
