# CREATE DATABASE StudentDB;

# USE StudentDB;

# CREATE TABLE Students (
#     StudentID INT PRIMARY KEY,
#     Name VARCHAR(50),
#     Age INT,
#     Department VARCHAR(50),
#     Marks INT
# );

# INSERT INTO Students VALUES
# (1, 'Rahul', 20, 'CSE', 85),
# (2, 'Anjali', 21, 'ECE', 78),
# (3, 'Kiran', 19, 'ME', 67),
# (4, 'Sneha', 22, 'CSE', 92),
# (5, 'Arjun', 20, 'EEE', 74);

# SELECT * FROM Students;

# SELECT Name, Marks
# FROM Students
# WHERE Marks > 80;

# UPDATE Students
# SET Marks = 88
# WHERE StudentID = 2;

# DELETE FROM Students
# WHERE StudentID = 3;

# ALTER TABLE Students
# ADD City VARCHAR(50);

# UPDATE Students
# SET City = 'Bangalore'
# WHERE StudentID = 1;

# UPDATE Students
# SET City = 'Mysore'
# WHERE StudentID = 2;

# UPDATE Students
# SET City = 'Hubli'
# WHERE StudentID = 4;

# SELECT * FROM Students;

# SELECT AVG(Marks) AS AverageMarks
# FROM Students;

# SELECT MAX(Marks) AS HighestMarks
# FROM Students;

# SELECT Department, COUNT(*) AS TotalStudents
# FROM Students
# GROUP BY Department;

# SELECT * FROM Students
# ORDER BY Marks DESC;