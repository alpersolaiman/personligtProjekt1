CREATE TABLE website_targets(
    id        INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name      TEXT NOT NULL,
    url       TEXT NOT NULL UNIQUE,
    is_active BOOLEAN NOT NULL DEFAULT true,
    added_at  TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE measurements_of_websites(
    measurement_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    target_id INTEGER NOT NULL REFERENCES website_targets(id),
    measured_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    succeeded BOOLEAN NOT NULL,
    duration_ms INTEGER,
    status_code INTEGER,
    error TEXT 
);