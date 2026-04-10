-- A1

CREATE TABLE dogs (
  DogID INT,
  DogName TEXT,
  Gender TEXT,
  Age INT
);

-- A2

ALTER TABLE dogs
	ADD COLUMN Owner TEXT

-- A3

ALTER TABLE dogs
  RENAME COLUMN Age TO DogAge;

-- A4

ALTER TABLE dogs
  DROP COLUMN Owner;

-- A5

DROP TABLE dogs;

-- A6

CREATE TABLE dogs (
  DogID INT PRIMARY KEY,
  DogName TEXT NOT NULL,
  Gender TEXT,
  Age INT
);

-- A7

INSERT INTO dogs (DogID, DogName, Gender, Age)
VALUES (1, 'Leo', 'Male', 1),
(2, 'Peter', 'Male', 2),
(3, 'Lara', 'Female', 3),
(4, 'Klara', 'Female', 4),
(10, 'Messi', 'Male', 10);

-- A8

SELECT DogName, Age FROM dogs;

-- A9

SELECT * FROM dogs;

-- A10

SELECT DogName, Age FROM dogs WHERE Age = 4 or Age = 10;

-- A11

DELETE FROM dogs WHERE DogID = 1;

-- A12

DELETE FROM dogs WHERE DogID != 10;