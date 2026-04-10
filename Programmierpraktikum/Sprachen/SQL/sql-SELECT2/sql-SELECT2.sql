-- A1

SELECT COUNT(*) FROM dogs;

-- A2

SELECT SUM(age) FROM dogs;

-- A3

SELECT AVG(owner_id) FROM dogs;

-- A4

SELECT MIN(age) FROM dogs;

-- A5

SELECT MAX(age) FROM dogs;

-- A6

SELECT AVG(age) FROM dogs WHERE gender = 'Female';

-- A7

SELECT SUM(age) FROM dogs WHERE breed = 'Golden Retriever';

-- A8

SELECT COUNT(*) FROM dogs WHERE gender = 'Male';

-- A9

SELECT breed, COUNT(*) AS Amount FROM dogs GROUP BY breed;

-- A10

SELECT owner_id, COUNT(*) AS Dogs FROM dogs GROUP BY owner_id;

-- A11

SELECT gender, AVG(age) AS AvgAge FROM dogs GROUP BY gender;

-- A12

SELECT owner_id, COUNT(*) AS Dogs FROM dogs GROUP BY owner_id HAVING COUNT(*) >= 2;

-- A13

SELECT breed, COUNT(*) AS Amount FROM dogs GROUP BY breed HAVING COUNT(*) >= 3;

-- A14

SELECT name, age FROM dogs ORDER BY age DESC;

-- A15

SELECT name, age, breed FROM dogs ORDER BY age DESC, breed ASC;

-- A16

SELECT COUNT(DISTINCT color) FROM dogs;

-- A17

SELECT DISTINCT breed FROM dogs;

-- A18

SELECT * FROM dogs WHERE name LIKE 'B%';

-- A19

SELECT * FROM dogs WHERE breed LIKE '%Retriever%';

-- A20

INSERT INTO dogs(name, breed, age, gender, color, birthdate, owner_ID) VALUES
('Shadow', 'Mixed', 2, 'Male', NULL, '2022-06-06', 13)

-- A21

SELECT * FROM dogs where color IS NULL;

-- A22

SELECT Count(*) as Colorless FROM dogs where color IS NULL;

-- A23

SELECT UPPER(name) FROM dogs;

-- A24

SELECT Name, LENGTH(name) AS NameLength FROM dogs;