CREATE DATABASE IF NOT EXISTS my_database;

USE my_database;

DROP TABLE IF EXISTS titanic;

CREATE TABLE titanic (
    PassengerId INT,
    Survived INT,
    Pclass INT,
    Name VARCHAR(255),
    Sex VARCHAR(20),
    Age DECIMAL(5,2) NULL,
    SibSp INT,
    Parch INT,
    Ticket VARCHAR(50),
    Fare DECIMAL(10,4),
    Cabin VARCHAR(100) NULL,
    Embarked VARCHAR(10) NULL
);

LOAD DATA INFILE '/var/lib/mysql-files/titanic.csv'
INTO TABLE titanic
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
    PassengerId,
    Survived,
    Pclass,
    Name,
    Sex,
    @Age,
    SibSp,
    Parch,
    Ticket,
    Fare,
    @Cabin,
    @Embarked
)
SET
    Age = NULLIF(@Age, ''),
    Cabin = NULLIF(@Cabin, ''),
    Embarked = NULLIF(TRIM(TRAILING '\r' FROM @Embarked), '');
