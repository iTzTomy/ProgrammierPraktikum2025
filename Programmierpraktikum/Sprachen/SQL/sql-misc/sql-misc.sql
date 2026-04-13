-- A1

CREATE TABLE websites (
  id INTEGER PRIMARY KEY,
  name TEXT,
  url TEXT,
  alexa INTEGER,
  country TEXT);
  
INSERT INTO websites(id, name, url, alexa, country) VALUES
(1, 'Google', 'https://www.google.com/', 1, 'USA'),
(2, 'Taobao', 'https://www.taobao.com/', 13, 'CN'),
(3, 'Runoob', 'http://www.runoob.com/', 5000, 'USA'),
(4, 'Weibo', 'http://weibo.com/', 20, 'CN'),
(5, 'Facebook', 'https://www.facebook.com/', 3, 'USA'),
(7, 'Stackoverflow', 'http://stackoverflow.com/', 0, 'IND'),
(8, 'Spiegel Online', 'https://www.spiegel.de/', NULL, 'DE'),
(9, 'Heise Online', 'https://www.heise.de/', 99999, 'DE');

-- A2

SELECT * 
FROM websites 
WHERE alexa between 1 and 20;

-- A3

SELECT * 
FROM websites 
WHERE alexa NOT between 1 and 20;

-- A4

SELECT * 
FROM websites 
WHERE alexa between 1 and 20 AND country != 'USA' AND country != 'IND';

-- A5

SELECT * 
FROM websites 
WHERE name between 'A' and 'H';

-- A6

CREATE TABLE access_log (
  aid INTEGER PRIMARY KEY, 
  site_id INTEGER, 
  count INTEGER, 
  date TEXT);

INSERT INTO access_log (aid, site_id, count, date) VALUES
(1, 1, 45, '2016-05-10'),
(2, 3, 100, '2016-05-13'),
(3, 1, 230, '2016-05-14'),
(4, 2, 10, '2016-05-14'),
(5, 5, 205, '2016-05-14'),
(6, 4, 13, '2016-05-15'),
(7, 3, 220, '2016-05-15'),
(8, 5, 545, '2016-05-16'),
(9, 3, 201, '2016-05-17');

-- A7

SELECT *
FROM access_log
WHERE date BETWEEN '2016-05-10' and '2016-05-14' 

-- A8

SELECT DATE('now');

-- A9

SELECT *, ROUND(JULIANDAY('now') - JULIANDAY(date)) as DaysSinceLastAccess 
FROM access_log 

-- A10

INSERT INTO access_log (aid, site_id, count, date) VALUES (10, 1, 150, DATE('now'));

-- A11

CREATE TABLE websites_backup AS
SELECT *
FROM websites;

-- A12

CREATE TABLE usa_websites AS
SELECT *
FROM websites
WHERE country = 'USA';

-- A13

CREATE TABLE high_traffic AS
SELECT *
FROM access_log
WHERE count > 100;

-- A14

INSERT INTO websites (id, name, url, alexa, country) VALUES (10, 'Test', NULL, NULL, 'DE'); -- Primary Key 10, da 8 schon existiert

-- A15

SELECT
    id,
    name,
    COALESCE(url, 'Keine URL') AS url,
    alexa,
    country
FROM websites;

-- A16

SELECT
    id,
    name,
    COALESCE(url, 'Keine URL') AS url,
    IFNULL(alexa, 99999) AS alexa,
    country
FROM websites;

-- A17

SELECT
    id,
    name,
    url,
    NULLIF(alexa, 99999) AS alexa,
    country
FROM websites;

-- A18

DROP TABLE IF EXISTS access_log;
CREATE TABLE access_log (
    aid INTEGER PRIMARY KEY,
    site_id INTEGER,
    count INTEGER,
    date TEXT);

-- A19

-- DELETE: langsam bei großen Datenmengen
-- DROP + CREATE: schneller & effizienter für komplettes Leeren + Neuaufbau