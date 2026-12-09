-- Préproduction uniquement. Ne pas appliquer à la base existante.
PRAGMA foreign_keys=ON;
CREATE TABLE IF NOT EXISTS subscriber (
 id INTEGER PRIMARY KEY,
 email_norm TEXT NOT NULL UNIQUE,
 display_name TEXT,
 language TEXT NOT NULL DEFAULT 'fr' CHECK(language IN ('fr','en','es')),
 status TEXT NOT NULL DEFAULT 'pending' CHECK(status IN ('pending','active','unsubscribed','suppressed')),
 source TEXT,
 consent_at TEXT,
 consent_evidence TEXT,
 welcome_state TEXT NOT NULL DEFAULT 'unknown' CHECK(welcome_state IN ('unknown','not_sent','sent','delivered')),
 created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS suppression (
 email_norm TEXT PRIMARY KEY, reason TEXT NOT NULL, recorded_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS campaign (
 id INTEGER PRIMARY KEY, edition TEXT NOT NULL UNIQUE, subject TEXT NOT NULL,
 state TEXT NOT NULL DEFAULT 'draft' CHECK(state IN ('draft','approved','cancelled','closed')),
 approved_at TEXT, content_digest TEXT
);
CREATE TABLE IF NOT EXISTS outbox (
 id INTEGER PRIMARY KEY, subscriber_id INTEGER NOT NULL REFERENCES subscriber(id),
 kind TEXT NOT NULL CHECK(kind IN ('welcome','newsletter')),
 edition TEXT NOT NULL,
 state TEXT NOT NULL DEFAULT 'held' CHECK(state IN ('held','ready','submitting','submitted','delivered','failed','ambiguous','cancelled')),
 provider_id TEXT, created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
 UNIQUE(subscriber_id,kind,edition)
);
CREATE TABLE IF NOT EXISTS delivery_event (
 id INTEGER PRIMARY KEY, provider_event_id TEXT UNIQUE,
 outbox_id INTEGER REFERENCES outbox(id), event_type TEXT NOT NULL, occurred_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS outbox_state_idx ON outbox(state);
CREATE TRIGGER IF NOT EXISTS outbox_held_only BEFORE INSERT ON outbox
WHEN NEW.state <> 'held' BEGIN SELECT RAISE(ABORT,'New messages must be held'); END;
CREATE TRIGGER IF NOT EXISTS outbox_check_ready BEFORE UPDATE OF state ON outbox
WHEN NEW.state IN ('ready','submitting') AND (
 NOT EXISTS(SELECT 1 FROM subscriber s WHERE s.id=NEW.subscriber_id AND s.status='active' AND s.consent_at IS NOT NULL AND s.consent_evidence IS NOT NULL AND NOT EXISTS(SELECT 1 FROM suppression x WHERE x.email_norm=s.email_norm))
 OR (NEW.kind='welcome' AND NOT EXISTS(SELECT 1 FROM subscriber s WHERE s.id=NEW.subscriber_id AND s.welcome_state='not_sent'))
 OR (NEW.kind='newsletter' AND NOT EXISTS(SELECT 1 FROM campaign c WHERE c.edition=NEW.edition AND c.state='approved' AND c.approved_at IS NOT NULL AND c.content_digest IS NOT NULL))
) BEGIN SELECT RAISE(ABORT,'Recipient or campaign not eligible'); END;

CREATE TABLE IF NOT EXISTS campaign_content (
 edition TEXT PRIMARY KEY REFERENCES campaign(edition),
 body TEXT NOT NULL,
 scheduled_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS preview_job (
 id INTEGER PRIMARY KEY,
 triggered_at TEXT NOT NULL,
 welcome_added INTEGER NOT NULL,
 newsletter_added INTEGER NOT NULL
);
