from db import execute_query

# ---------------- CLEAR TABLE (KEEP STRUCTURE) ----------------
print(execute_query("""
DELETE FROM admission_register;
"""))

# Optional (resets auto-increment ID)
print(execute_query("""
ALTER TABLE admission_register AUTO_INCREMENT = 1;
"""))

# ---------------- INSERT SAMPLE DATA ----------------
print(execute_query("""
INSERT INTO admission_register 
(student_name, usn, branch, year, section, phone, address) 
VALUES
('Aarav', '4MC22CS001', 'CSE', 4, 'A', '9876500001', 'Bangalore'),
('Vivaan', '4MC22CS002', 'CSE', 4, 'A', '9876500002', 'Bangalore'),
('Aditya', '4MC22CS003', 'CSE', 4, 'B', '9876500003', 'Mysore'),
('Krishna', '4MC22EC004', 'ECE', 4, 'A', '9876500004', 'Tumkur'),
('Arjun', '4MC22EC005', 'ECE', 4, 'B', '9876500005', 'Mangalore'),
('Sai', '4MC22ME006', 'ME', 3, 'A', '9876500006', 'Hubli'),
('Rohan', '4MC22ME007', 'ME', 3, 'B', '9876500007', 'Belgaum'),
('Kiran', '4MC22CV008', 'Civil', 2, 'A', '9876500008', 'Davangere'),
('Manoj', '4MC22CV009', 'Civil', 2, 'B', '9876500009', 'Shimoga'),
('Nikhil', '4MC22IS010', 'ISE', 4, 'A', '9876500010', 'Bangalore'),

('Varun', '4MC22IS011', 'ISE', 4, 'B', '9876500011', 'Mysore'),
('Tejas', '4MC22CS012', 'CSE', 3, 'A', '9876500012', 'Tumkur'),
('Harsha', '4MC22CS013', 'CSE', 3, 'B', '9876500013', 'Mandya'),
('Pavan', '4MC22EC014', 'ECE', 2, 'A', '9876500014', 'Udupi'),
('Shreyas', '4MC22EC015', 'ECE', 2, 'B', '9876500015', 'Chitradurga'),
('Akash', '4MC22ME016', 'ME', 1, 'A', '9876500016', 'Hassan'),
('Deepak', '4MC22ME017', 'ME', 1, 'B', '9876500017', 'Raichur'),
('Siddharth', '4MC22CV018', 'Civil', 3, 'A', '9876500018', 'Bijapur'),
('Gokul', '4MC22CV019', 'Civil', 3, 'B', '9876500019', 'Gulbarga'),
('Yash', '4MC22IS020', 'ISE', 2, 'A', '9876500020', 'Bangalore');
"""))

# ---------------- FETCH ----------------
print(execute_query("SELECT * FROM admission_register"))