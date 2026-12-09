import sqlite3
from pathlib import Path
db=sqlite3.connect(':memory:')
db.executescript(Path(__file__).with_name('schema.sql').read_text())
db.execute("INSERT INTO subscriber(email_norm,status,consent_at,consent_evidence,welcome_state) VALUES('a@example.invalid','active','2026-12-01','fixture','not_sent')")
db.execute("INSERT INTO outbox(subscriber_id,kind,edition) VALUES(1,'welcome','initial')")
try:
    db.execute("INSERT INTO outbox(subscriber_id,kind,edition) VALUES(1,'welcome','initial')")
    raise AssertionError('duplicate permitted')
except sqlite3.IntegrityError:
    pass
db.execute("UPDATE outbox SET state='ready' WHERE id=1")
db.execute("INSERT INTO suppression(email_norm,reason) VALUES('a@example.invalid','test')")
try:
    db.execute("UPDATE outbox SET state='submitting' WHERE id=1")
    raise AssertionError('suppressed permitted')
except sqlite3.IntegrityError:
    pass
print('SQL guards passed')
