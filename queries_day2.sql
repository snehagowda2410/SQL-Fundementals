-- SQL JOINS: WEEK 1 DAY 2

-- Create Students table
CREATE TABLE Students (
    student_id INTEGER PRIMARY KEY,
    name TEXT,
    department TEXT
);

-- Create Marks table
CREATE TABLE Marks (
    mark_id INTEGER PRIMARY KEY,
    student_id INTEGER,
    marks INTEGER
);

-- Insert student records
INSERT INTO Students VALUES
(1, 'Sneha', 'BCA'),
(2, 'Rahul', 'BBA'),
(3, 'Priya', 'BCA'),
(4, 'Amit', 'BCom');

-- Insert marks records
INSERT INTO Marks VALUES
(1, 1, 90),
(2, 2, 85),
(3, 3, 95),
(4, 5, 75);
-- 1. INNER JOIN

SELECT
    Students.name,
    Marks.marks
FROM Students
INNER JOIN Marks
ON Students.student_id = Marks.student_id;
-- 2. LEFT JOIN

SELECT
    Students.name,
    Marks.marks
FROM Students
LEFT JOIN Marks
ON Students.student_id = Marks.student_id;
-- 3. RIGHT JOIN

SELECT
    Students.name,
    Marks.marks
FROM Students
RIGHT JOIN Marks
ON Students.student_id = Marks.student_id;
-- 4. FULL OUTER JOIN

SELECT
    Students.name,
    Marks.marks
FROM Students
FULL OUTER JOIN Marks
ON Students.student_id = Marks.student_id;
-- 5. FIND DUPLICATE JOIN RECORDS

SELECT
    Students.student_id,
    Students.name,
    COUNT(Marks.mark_id) AS total_records
FROM Students
INNER JOIN Marks
ON Students.student_id = Marks.student_id
GROUP BY Students.student_id, Students.name
HAVING COUNT(Marks.mark_id) > 1;
-- 6. SELF JOIN

CREATE TABLE Employees (
    employee_id INTEGER PRIMARY KEY,
    employee_name TEXT,
    manager_id INTEGER
);

INSERT INTO Employees VALUES
(1, 'Ravi', NULL),
(2, 'Sneha', 1),
(3, 'Rahul', 1),
(4, 'Priya', 2);

SELECT
    E.employee_name AS Employee,
    M.employee_name AS Manager
FROM Employees E
LEFT JOIN Employees M
ON E.manager_id = M.employee_id;
-- 7. TABLE ALIASES

SELECT
    S.name,
    M.marks
FROM Students AS S
INNER JOIN Marks AS M
ON S.student_id = M.student_id;