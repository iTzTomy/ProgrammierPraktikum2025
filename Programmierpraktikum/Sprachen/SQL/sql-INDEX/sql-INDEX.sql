-- A1

CREATE TABLE performance_test (
    id INTEGER PRIMARY KEY,
    random_number INTEGER,
    category TEXT
);

-- A2

INSERT INTO performance_test (random_number, category)
SELECT 
  ABS(RANDOM() % 1000000) as random_number,
  CASE ABS(RANDOM() % 3)
    WHEN 0 THEN 'A'
    WHEN 1 THEN 'B'
    ELSE 'C'
  END as category
FROM (
  WITH RECURSIVE numbers(x) AS (
    SELECT 1
    UNION ALL
    SELECT x + 1 FROM numbers WHERE x < 1000000
  )
  SELECT x FROM numbers
);

-- A3

CREATE INDEX idx_category ON performance_test (category);

SELECT name FROM sqlite_master 
WHERE type = 'index' AND tbl_name = 'performance_test';

-- A4

DROP INDEX idx_category;

-- F1

-- Schritt 0: Tabelle für Zeitmessung anlegen
DROP TABLE IF EXISTS timing;
CREATE TABLE timing (
  label TEXT,
  ts REAL
);

-- Schritt 1: Startzeit
INSERT INTO timing VALUES ('start', julianday('now'));

CREATE TABLE performance_test (
    id INTEGER PRIMARY KEY,
    random_number INTEGER,
    category TEXT
);

-- Schritt 2A: Tabelle befüllen
INSERT INTO performance_test (random_number, category)
SELECT 
  ABS(RANDOM() % 1000000),
  CASE ABS(RANDOM() % 3)
    WHEN 0 THEN 'A'
    WHEN 1 THEN 'B'
    ELSE 'C'
  END
FROM (
  WITH RECURSIVE numbers(x) AS (
    SELECT 1
    UNION ALL
    SELECT x + 1 FROM numbers WHERE x < 1000000
  )
  SELECT x FROM numbers
);

-- Schritt 3: Endzeit
INSERT INTO timing VALUES ('stop', julianday('now'));

-- Schritt 4: Zeit berechnen
SELECT (stop.ts - start.ts) * 86400 AS elapsed_seconds
FROM timing start, timing stop
WHERE start.label='start' AND stop.label='stop';

-- F2

-- Schritt 0: Timing-Tabelle
DROP TABLE IF EXISTS timing;
CREATE TABLE timing (
  label TEXT,
  ts REAL
);

-- Schritt 1: Startzeit
INSERT INTO timing VALUES ('start', julianday('now'));

-- Schritt 2B: Abfrage OHNE Index messen
INSERT INTO timing
SELECT 'dummy', julianday('now')
FROM (
  SELECT COUNT(*)
  FROM performance_test
  WHERE random_number BETWEEN 1 AND 500000
) AS q;

-- Schritt 3: Endzeit
INSERT INTO timing VALUES ('stop', julianday('now'));

-- Schritt 4: Zeit berechnen
SELECT (stop.ts - start.ts) * 86400 AS elapsed_seconds
FROM timing start, timing stop
WHERE start.label='start' AND stop.label='stop';

-- F3

-- Schritt 0: Timing-Tabelle
DROP TABLE IF EXISTS timing;
CREATE TABLE timing (
  label TEXT,
  ts REAL
);

-- Schritt 1: Startzeit
INSERT INTO timing VALUES ('start', julianday('now'));

-- Schritt 2C: INDEX erstellen
CREATE INDEX idx_random_number ON performance_test (random_number);

-- Schritt 3: Endzeit
INSERT INTO timing VALUES ('stop', julianday('now'));

-- Schritt 4: Zeit berechnen
SELECT (stop.ts - start.ts) * 86400 AS elapsed_seconds
FROM timing start, timing stop
WHERE start.label='start' AND stop.label='stop';


-- F4

-- Schritt 0: Timing-Tabelle
DROP TABLE IF EXISTS timing;
CREATE TABLE timing (
  label TEXT,
  ts REAL
);

-- Schritt 1: Startzeit
INSERT INTO timing VALUES ('start', julianday('now'));

-- Schritt 2D: Abfrage MIT Index
INSERT INTO timing
SELECT 'dummy', julianday('now')
FROM (
  SELECT COUNT(*)
  FROM performance_test
  WHERE random_number BETWEEN 1 AND 500000
) AS q;

-- Schritt 3: Endzeit
INSERT INTO timing VALUES ('stop', julianday('now'));

-- Schritt 4: Zeit berechnen
SELECT (stop.ts - start.ts) * 86400 AS elapsed_seconds
FROM timing start, timing stop
WHERE start.label='start' AND stop.label='stop';

-- F5

-- Schritt 0: Timing-Tabelle
DROP TABLE IF EXISTS timing;
CREATE TABLE timing (
  label TEXT,
  ts REAL
);

-- Schritt 1: Startzeit
INSERT INTO timing VALUES ('start', julianday('now'));

-- Schritt 2: Abfrage
INSERT INTO timing
SELECT 'dummy', julianday('now')
FROM (
  SELECT COUNT(*)
  FROM performance_test
  WHERE random_number BETWEEN 500000 AND 600000
) AS q;

-- Schritt 3: Endzeit
INSERT INTO timing VALUES ('stop', julianday('now'));

-- Schritt 4: Zeit berechnen
SELECT (stop.ts - start.ts) * 86400 AS elapsed_seconds
FROM timing start, timing stop
WHERE start.label='start' AND stop.label='stop';

-- A5

CREATE INDEX numCat ON performance_test (random_number, category);

-- A6

-- Schritt 0: Timing-Tabelle
DROP TABLE IF EXISTS timing;
CREATE TABLE timing (
  label TEXT,
  ts REAL
);

-- Schritt 1: Startzeit
INSERT INTO timing VALUES ('start', julianday('now'));

-- Schritt 2: Abfrage MIT mehrspaltigem Index
INSERT INTO timing
SELECT 'dummy', julianday('now')
FROM (
  SELECT COUNT(*)
  FROM performance_test
  WHERE random_number BETWEEN 100000 AND 200000
    AND category = 'A'
) AS q;

-- Schritt 3: Endzeit
INSERT INTO timing VALUES ('stop', julianday('now'));

-- Schritt 4: Zeit berechnen
SELECT (stop.ts - start.ts) * 86400 AS elapsed_seconds
FROM timing start, timing stop
WHERE start.label='start' AND stop.label='stop';

-- A7

DROP INDEX numCat;


