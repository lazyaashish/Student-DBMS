CREATE DATABASE IF NOT EXISTS school;
USE school;
CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL
);

INSERT INTO students (name, email, password) VALUES
('John Doe', 'john@example.com', SHA2('password123', 256)),
('Jane Smith', 'jane@example.com', SHA2('mypassword', 256)),
('Aashish Raj', 'aashish@example.com', SHA2('123456', 256));
