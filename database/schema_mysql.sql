-- Request Management System MySQL Schema
-- Creates the database and tables for general request submissions

-- Drop existing tables if they exist
DROP TABLE IF EXISTS requests;

-- Requests table: stores all request submissions
CREATE TABLE requests (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_name VARCHAR(255) NOT NULL,
    student_id VARCHAR(50) NOT NULL,
    department VARCHAR(100) NOT NULL,
    subject VARCHAR(255) NOT NULL,
    description TEXT NOT NULL,
    leave_datetime DATETIME NOT NULL,  -- Required: when the student is leaving
    return_datetime DATETIME DEFAULT NULL,  -- Optional: when the student will return
    contact_number VARCHAR(20) NOT NULL,
    attachment_path VARCHAR(255) DEFAULT NULL,
    status ENUM('pending', 'coordinator_approved', 'approved', 'rejected') NOT NULL DEFAULT 'pending',
    coordinator_status ENUM('approved', 'rejected') DEFAULT NULL,
    hod_status ENUM('approved', 'rejected') DEFAULT NULL,
    coordinator_remarks TEXT DEFAULT NULL,
    hod_remarks TEXT DEFAULT NULL,
    coordinator_approved_at DATETIME DEFAULT NULL,
    hod_approved_at DATETIME DEFAULT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    -- Indexes for faster queries
    INDEX idx_student_id (student_id),
    INDEX idx_status (status),
    INDEX idx_created_at (created_at DESC)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
