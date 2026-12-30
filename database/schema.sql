CREATE DATABASE IF NOT EXISTS smart_campus_lost_found CHARACTER SET utf8mb4;
USE smart_campus_lost_found;

CREATE TABLE IF NOT EXISTS users (
  user_id INT AUTO_INCREMENT PRIMARY KEY,
  full_name VARCHAR(100) NOT NULL,
  email VARCHAR(150) NOT NULL UNIQUE,
  phone VARCHAR(15) NOT NULL,
  department VARCHAR(80) NOT NULL,
  year_of_study TINYINT NULL,
  password_hash VARCHAR(100) NOT NULL,
  role ENUM('student','staff','admin') NOT NULL DEFAULT 'student'
);

CREATE TABLE IF NOT EXISTS lost_items (
  lost_item_id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT NOT NULL,
  item_name VARCHAR(100) NOT NULL,
  category VARCHAR(50) NOT NULL,
  description TEXT NOT NULL,
  lost_date DATE NOT NULL,
  location VARCHAR(100) NOT NULL,
  image_path VARCHAR(255),
  status ENUM('LOST','RETURNED','WITHDRAWN') NOT NULL DEFAULT 'LOST',
  FOREIGN KEY (user_id) REFERENCES users(user_id),
  INDEX (category, status)
);

CREATE TABLE IF NOT EXISTS found_items (
  found_item_id INT AUTO_INCREMENT PRIMARY KEY,
  finder_id INT NOT NULL,
  item_name VARCHAR(100) NOT NULL,
  category VARCHAR(50) NOT NULL,
  description TEXT NOT NULL,
  found_date DATE NOT NULL,
  location VARCHAR(100) NOT NULL,
  image_path VARCHAR(255),
  status ENUM('AVAILABLE','RETURNED','UNAVAILABLE') NOT NULL DEFAULT 'AVAILABLE',
  FOREIGN KEY (finder_id) REFERENCES users(user_id),
  INDEX (category, status)
);

CREATE TABLE IF NOT EXISTS claims (
  claim_id INT AUTO_INCREMENT PRIMARY KEY,
  found_item_id INT NOT NULL,
  claimant_id INT NOT NULL,
  lost_item_id INT NULL,
  description TEXT NOT NULL,
  submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  claim_status ENUM('PENDING','APPROVED','REJECTED') NOT NULL DEFAULT 'PENDING',
  assigned_staff_id INT NULL,
  reviewer_id INT NULL,
  remarks VARCHAR(500),
  -- NULL for rejected claims, so a rejected user may claim again
  active_key TINYINT GENERATED ALWAYS AS (IF(claim_status='REJECTED', NULL, 1)) STORED,
  UNIQUE (found_item_id, claimant_id, active_key),
  FOREIGN KEY (found_item_id) REFERENCES found_items(found_item_id),
  FOREIGN KEY (claimant_id) REFERENCES users(user_id),
  FOREIGN KEY (lost_item_id) REFERENCES lost_items(lost_item_id),
  FOREIGN KEY (assigned_staff_id) REFERENCES users(user_id),
  FOREIGN KEY (reviewer_id) REFERENCES users(user_id)
);
