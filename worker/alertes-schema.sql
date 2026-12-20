-- LOT-C — Alertes tournois : table D1 du worker « stats » (base DB existante).
-- Destination dans le dépôt : worker/alertes-schema.sql (documentation) —
-- la création effective se fait par le tableau SCHEMA du worker (voir
-- patch-worker.md, patch W1) puis un appel à la route /setup.
-- Aucune adresse e-mail ne doit sortir de cette base (jamais d'export en
-- clair, jamais dans le dépôt).
--
-- Conventions alignées sur le reste du worker : horodatages en millisecondes
-- (Date.now()), comme les tables hits / mailq / profs.

CREATE TABLE IF NOT EXISTS alertes_tournois (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    tournoi_id     TEXT NOT NULL,          -- "t-<debut>-<slug nom+dep>", motif de annonces_json()
    tournoi_nom    TEXT NOT NULL,          -- copie au moment de l'inscription (le nom peut changer)
    tournoi_debut  TEXT NOT NULL,          -- AAAA-MM-JJ, copie de contrôle
    email          TEXT NOT NULL,
    type_alerte    TEXT NOT NULL DEFAULT 'les-deux',  -- 'ouverture' | 'rappel' | 'les-deux'
    token          TEXT NOT NULL UNIQUE,   -- jeton de désinscription (aléatoire, 32 hex)
    created_at     INTEGER NOT NULL,       -- ms epoch (Date.now())
    sent_ouverture INTEGER,                -- ms quand l'alerte d'ouverture est partie (NULL = pas encore)
    sent_rappel_j7 INTEGER,
    sent_rappel_j2 INTEGER,
    statut         TEXT NOT NULL DEFAULT 'actif'  -- 'actif' | 'desabo' | 'tournoi_disparu' | 'stop_global'
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_alertes_uniq
    ON alertes_tournois (tournoi_id, email, type_alerte);

CREATE INDEX IF NOT EXISTS idx_alertes_email ON alertes_tournois (email);
CREATE INDEX IF NOT EXISTS idx_alertes_tournoi ON alertes_tournois (tournoi_id);
