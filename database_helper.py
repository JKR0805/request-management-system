"""
DatabaseHelper - Manages all database operations for the Request Management System.
Uses MySQL with mysql-connector-python and prepared statements for security.
"""

import mysql.connector
from mysql.connector import Error
from datetime import datetime
import config


class DatabaseHelper:
    """Database helper class for managing request operations."""
    
    def __init__(self):
        """Initialize database helper with configuration."""
        self.db_config = config.get_database_config()
        print(f"Initializing Request System database: {self.db_config['database']}")
        self.initialize_database()
    
    def initialize_database(self):
        """
        Create database and tables if they don't exist.
        This runs automatically on application startup.
        """
        try:
            # Connect to MySQL server without specifying database
            connection = mysql.connector.connect(
                host=self.db_config['host'],
                port=self.db_config['port'],
                user=self.db_config['user'],
                password=self.db_config['password']
            )
            cursor = connection.cursor()
            
            # Create database if it doesn't exist
            db_name = self.db_config['database']
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
            print(f"✓ Database '{db_name}' ready")
            
            # Use the database
            cursor.execute(f"USE {db_name}")
            
            # Create requests table if it doesn't exist
            create_table_sql = """
            CREATE TABLE IF NOT EXISTS requests (
                id INT AUTO_INCREMENT PRIMARY KEY,
                student_name VARCHAR(255) NOT NULL,
                student_id VARCHAR(50) NOT NULL,
                department VARCHAR(100) NOT NULL,
                subject VARCHAR(255) NOT NULL,
                description TEXT NOT NULL,
                leave_datetime DATETIME NOT NULL,
                return_datetime DATETIME DEFAULT NULL,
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
                
                INDEX idx_student_id (student_id),
                INDEX idx_status (status),
                INDEX idx_created_at (created_at DESC)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
            """
            
            cursor.execute(create_table_sql)
            print(f"✓ Table 'requests' ready")
            
            connection.commit()
            cursor.close()
            connection.close()
            
            print("✓ Database initialization complete")
            
        except Error as e:
            print(f"Error initializing database: {e}")
            import traceback
            traceback.print_exc()
            raise
    
    def get_connection(self):
        """
        Get a database connection.
        
        Returns:
            mysql.connector.connection: Database connection object
            
        Raises:
            Error: If connection fails
        """
        try:
            connection = mysql.connector.connect(**self.db_config)
            return connection
        except Error as e:
            print(f"Error connecting to MySQL: {e}")
            raise
    
    def create_request(self, params):
        """
        Create a new request from a student.
        
        Args:
            params (dict): Dictionary containing request details
            
        Returns:
            int: Request ID if successful, -1 otherwise
        """
        sql = """
            INSERT INTO requests (
                student_name, student_id, department, subject,
                description, leave_datetime, return_datetime, 
                contact_number, attachment_path, status
            ) VALUES (
                %s, %s, %s, %s, %s, %s, %s, %s, %s, 'pending'
            )
        """
        
        try:
            connection = self.get_connection()
            cursor = connection.cursor()
            
            cursor.execute(sql, (
                params['student_name'],
                params['student_id'],
                params['department'],
                params['subject'],
                params['description'],
                params['leave_datetime'],
                params['return_datetime'],
                params['contact_number'],
                params['attachment_path']
            ))
            
            connection.commit()
            request_id = cursor.lastrowid
            print(f"Created request with ID: {request_id}")
            
            cursor.close()
            connection.close()
            
            return request_id
            
        except Error as e:
            print(f"Error creating request: {e}")
            import traceback
            traceback.print_exc()
            return -1
    
    def get_all_requests(self):
        """
        Get all requests (for coordinator/HOD view).
        
        Returns:
            list: List of all requests as dictionaries
        """
        sql = "SELECT * FROM requests ORDER BY created_at DESC"
        
        try:
            connection = self.get_connection()
            cursor = connection.cursor(dictionary=True)
            
            cursor.execute(sql)
            requests = cursor.fetchall()
            
            # Convert datetime objects to strings for JSON serialization
            for req in requests:
                for key, value in req.items():
                    if isinstance(value, datetime):
                        req[key] = value.strftime('%Y-%m-%d %H:%M:%S')
            
            cursor.close()
            connection.close()
            
            return requests
            
        except Error as e:
            print(f"Error fetching all requests: {e}")
            return []
    
    def get_request_by_id(self, request_id):
        """
        Get a specific request by ID (for student status lookup).
        
        Args:
            request_id (int): The request ID to fetch
            
        Returns:
            dict: Request data or None if not found
        """
        sql = "SELECT * FROM requests WHERE id = %s"
        
        try:
            connection = self.get_connection()
            cursor = connection.cursor(dictionary=True)
            
            cursor.execute(sql, (request_id,))
            request_data = cursor.fetchone()
            
            if request_data:
                # Convert datetime objects to strings for JSON serialization
                for key, value in request_data.items():
                    if isinstance(value, datetime):
                        request_data[key] = value.strftime('%Y-%m-%d %H:%M:%S')
            
            cursor.close()
            connection.close()
            
            return request_data
            
        except Error as e:
            print(f"Error fetching request by ID: {e}")
            return None
    
    def get_requests_by_status(self, status):
        """
        Get requests by status.
        
        Args:
            status (str): Status to filter by
            
        Returns:
            list: List of requests matching status
        """
        sql = "SELECT * FROM requests WHERE status = %s ORDER BY created_at DESC"
        
        try:
            connection = self.get_connection()
            cursor = connection.cursor(dictionary=True)
            
            cursor.execute(sql, (status,))
            requests = cursor.fetchall()
            
            # Convert datetime objects to strings for JSON serialization
            for req in requests:
                for key, value in req.items():
                    if isinstance(value, datetime):
                        req[key] = value.strftime('%Y-%m-%d %H:%M:%S')
            
            cursor.close()
            connection.close()
            
            return requests
            
        except Error as e:
            print(f"Error fetching requests by status: {e}")
            return []
    
    def get_request_by_id(self, request_id):
        """
        Get a single request by ID.
        
        Args:
            request_id (int): Request ID
            
        Returns:
            dict: Request details, or None if not found
        """
        sql = "SELECT * FROM requests WHERE id = %s"
        
        try:
            connection = self.get_connection()
            cursor = connection.cursor(dictionary=True)
            
            cursor.execute(sql, (request_id,))
            request_data = cursor.fetchone()
            
            if request_data:
                # Convert datetime objects to strings
                for key, value in request_data.items():
                    if isinstance(value, datetime):
                        request_data[key] = value.strftime('%Y-%m-%d %H:%M:%S')
            
            cursor.close()
            connection.close()
            
            return request_data
            
        except Error as e:
            print(f"Error fetching request by ID: {e}")
            return None
    
    def update_coordinator_status(self, request_id, approved, remarks):
        """
        Update coordinator approval status.
        
        Args:
            request_id (int): Request ID
            approved (bool): True for approve, False for reject
            remarks (str): Coordinator's remarks
            
        Returns:
            bool: True if successful, False otherwise
        """
        coordinator_status = 'approved' if approved else 'rejected'
        overall_status = 'coordinator_approved' if approved else 'rejected'
        
        sql = """
            UPDATE requests 
            SET coordinator_status = %s,
                status = %s,
                coordinator_remarks = %s,
                coordinator_approved_at = NOW()
            WHERE id = %s AND status = 'pending'
        """
        
        try:
            connection = self.get_connection()
            cursor = connection.cursor()
            
            cursor.execute(sql, (
                coordinator_status,
                overall_status,
                remarks,
                request_id
            ))
            
            rows_affected = cursor.rowcount
            connection.commit()
            
            print(f"Coordinator status updated for request {request_id}: "
                  f"{coordinator_status} ({rows_affected} rows)")
            
            cursor.close()
            connection.close()
            
            return rows_affected > 0
            
        except Error as e:
            print(f"Error updating coordinator status: {e}")
            return False
    
    def update_hod_status(self, request_id, approved, remarks):
        """
        Update HOD approval status.
        
        Args:
            request_id (int): Request ID
            approved (bool): True for approve, False for reject
            remarks (str): HOD's remarks
            
        Returns:
            bool: True if successful, False otherwise
        """
        hod_status = 'approved' if approved else 'rejected'
        overall_status = 'approved' if approved else 'rejected'
        
        sql = """
            UPDATE requests 
            SET hod_status = %s,
                status = %s,
                hod_remarks = %s,
                hod_approved_at = NOW()
            WHERE id = %s AND status = 'coordinator_approved'
        """
        
        try:
            connection = self.get_connection()
            cursor = connection.cursor()
            
            cursor.execute(sql, (
                hod_status,
                overall_status,
                remarks,
                request_id
            ))
            
            rows_affected = cursor.rowcount
            connection.commit()
            
            print(f"HOD status updated for request {request_id}: "
                  f"{hod_status} ({rows_affected} rows)")
            
            cursor.close()
            connection.close()
            
            return rows_affected > 0
            
        except Error as e:
            print(f"Error updating HOD status: {e}")
            return False
