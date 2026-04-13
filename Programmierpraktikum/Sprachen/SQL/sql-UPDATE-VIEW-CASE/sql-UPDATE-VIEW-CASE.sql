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
(5, 'Facebook', 'https://www.facebook.com/', 3, 'USA');

-- A2

UPDATE websites
SET alexa = 4689
WHERE name = 'Runoob';

-- A3

UPDATE websites
SET alexa = 2, country = 'Global'
WHERE name = 'Facebook';

-- A4

UPDATE websites
SET country = 'China'
WHERE country = 'CN';

-- A5

SELECT * FROM websites 

-- A6

UPDATE websites
SET country = 'TEST';

-- A7

SELECT * FROM websites;

-- A9

CREATE VIEW usa_websites AS
SELECT *
FROM websites
WHERE country = 'USA';

-- A10

CREATE VIEW top_websites AS
SELECT *
FROM websites
WHERE Alexa <= 100;

-- A11

SELECT * FROM usa_website;
SELECT * FROM top_websites; 

-- A12

DROP VIEW IF EXISTS usa_website;

-- A13

-- SQLITE_ERROR: sqlite3 result code 1: no such table: usa_website

-- A14

CREATE VIEW usa_websites AS
SELECT *
FROM websites
WHERE country = 'USA';

-- A15

CREATE VIEW website_info AS
SELECT name as site_name, url as domain, alexa as popularity_rank, country as region
FROM websites;

-- A16

CREATE VIEW website_categories AS
SELECT name as site_name, url as domain, alexa as popularity_rank, country as region,
  CASE
    WHEN alexa <= 10 THEN 'Top Tier'
    ELSE 'Standard'
  END AS category
FROM websites;

-- A17

UPDATE websites
SET alexa = 2
WHERE name = 'Google';

-- A18 

SELECT * FROM top_websites; -- alexa von Google wurde auch zu einer 2 geändert 

-- A19

SELECT * FROM website_categories; -- alexa von Google wurde auch zu einer 2 geändert 

-- A20

CREATE VIEW outdated_rankings AS
SELECT *
FROM websites
WHERE Alexa > 1000;

-- A21

ALTER TABLE websites
ADD COLUMN status TEXT DEFAULT 'active';

-- A22

UPDATE websites 
SET status = 'needs_review'
WHERE alexa > 1000;

-- A23 

CREATE VIEW website_summary AS
SELECT country, count(*)
FROM websites
GROUP BY country;

-- A24

CREATE VIEW website_summary AS
SELECT country, count(*), AVG(alexa) AS AverageAlexaScore
FROM websites
GROUP BY country;