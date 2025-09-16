CREATE TABLE `vertical-theory-413015.assignment.Patient` (
  patient_id INT,
  name STRING,
  date_of_birth DATE,
  sex STRING,
  address STRING,
  marital_status STRING
);

CREATE TABLE `vertical-theory-413015.assignment.Therapist` (
  therapist_id INT,
  name STRING,
  practice_since DATE,
  sex STRING,
  date_of_birth DATE,
  address STRING,
  nr_available_spots INT
);

CREATE TABLE `vertical-theory-413015.assignment.Match` (
  match_id INT,
  patient_id INT,
  therapist_id INT,
  therapist_status STRING,
  patient_status STRING
);


-- Insert sample patients
INSERT INTO `vertical-theory-413015.assignment.Patient` (patient_id, name, date_of_birth, sex, address, marital_status)
VALUES
  (1, 'John Doe', '1990-05-15', 'Male', '123 Main St', 'Single'),
  (2, 'Jane Smith', '1985-08-20', 'Female', '456 Oak Ave', 'Married'),
  (3, 'David Johnson', '1978-12-10', 'Male', '789 Elm Blvd', 'Divorced'),
  (4, 'Emily Brown', '1995-04-25', 'Female', '101 Pine Dr', 'Single'),
  (5, 'Michael Williams', '1982-07-30', 'Male', '222 Cedar Ln', 'Married'),
  (6, 'Sarah Anderson', '1993-09-12', 'Female', '333 Maple Rd', 'Single'),
  (7, 'Robert Miller', '1975-03-05', 'Male', '444 Birch Ave', 'Widowed'),
  (8, 'Jessica Wilson', '1988-11-18', 'Female', '555 Spruce St', 'Married'),
  (9, 'Daniel Martinez', '1991-06-22', 'Male', '666 Pinecone Dr', 'Single'),
  (10, 'Elizabeth Taylor', '1980-02-14', 'Female', '777 Acorn Ln', 'Married');


-- Insert sample therapists
INSERT INTO `vertical-theory-413015.assignment.Therapist` (therapist_id, name, practice_since, sex, date_of_birth, address, nr_available_spots)
VALUES
  (1, 'Dr. Smith', '2005-01-01', 'Male', '1970-08-12', '123 Main St', 2),
  (2, 'Dr. Johnson', '2010-03-15', 'Female', '1980-05-25', '456 Oak Ave', 0),
  (3, 'Dr. Brown', '2008-11-20', 'Male', '1975-12-30', '789 Elm Blvd', 2),
  (4, 'Dr. Wilson', '2015-06-10', 'Female', '1985-04-18', '101 Pine Dr', 0),
  (5, 'Dr. Williams', '2013-09-05', 'Male', '1982-07-30', '222 Cedar Ln', 2),
  (6, 'Dr. Anderson', '2012-02-15', 'Female', '1978-09-12', '333 Maple Rd', 1),
  (7, 'Dr. Miller', '2007-07-01', 'Male', '1970-03-05', '444 Birch Ave', 3),
  (8, 'Dr. Martinez', '2019-04-20', 'Female', '1988-06-22', '555 Spruce St', 3),
  (9, 'Dr. Taylor', '2011-10-30', 'Male', '1975-02-14', '666 Pinecone Dr', 5),
  (10, 'Dr. Anderson', '2018-08-08', 'Female', '1980-08-22', '777 Acorn Ln', 0);


