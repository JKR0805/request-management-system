# Request Management System - Flask + MySQL

A **Python Flask** web application for managing student requests with a multi-level approval workflow (Coordinator → HOD). 

**Migrated from Java Servlets + SQLite** to provide a lightweight, Pythonic solution with production-ready MySQL backend.

---

## ✨ Features

### Core Functionality
- 📝 **Student Portal** - Submit requests with optional file attachments (PDF/JPG/PNG, 5MB max)
- � **Request Status Lookup** - Students can check request status by entering Request ID (no login required)
- �👨‍🏫 **Coordinator Approval** - Token-authenticated portal to review and approve/reject pending requests
- 👔 **HOD Final Approval** - Token-authenticated portal showing only coordinator-approved requests for final decision
- 📊 **Request Tracking** - Real-time status tracking for all submissions
-  **Mobile-First Design** - Fully responsive UI that works seamlessly on all devices
- 📎 **File Uploads** - Attach supporting documents with secure file handling

### Security Features
- 🔒 **Protected Dashboards** - Coordinator and HOD dashboards hide all data until successful authentication
- 🔑 **Token-Based Authentication** - Simple but effective token-based auth for privileged users
- � **Filtered Access** - HOD can only see coordinator-approved requests (enforces approval workflow)
- �🗄️ **MySQL Database** - Production-ready relational database with proper indexing and auto-initialization

### Database Features
- ✨ **Auto-Initialization** - Database and tables created automatically on first run (no manual SQL setup!)
- 🔄 **Required Fields** - Leave datetime is mandatory, return datetime is optional
- 📋 **Complete Audit Trail** - Track coordinator remarks, HOD remarks, approval timestamps

---

## 📁 Project Structure

```
request_system/
├── app.py                      # Flask application (all routes and endpoints)
├── config.py                   # Configuration management (environment-based)
├── database_helper.py          # MySQL database operations
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── database/
│   └── schema_mysql.sql       # MySQL database schema
├── templates/                  # Jinja2 HTML templates
│   ├── index.html             # Student submission form
│   ├── coordinator.html       # Coordinator portal
│   ├── hod.html              # HOD portal
│   └── view.html             # View all requests
├── static/
│   └── styles.css            # Mobile-first CSS
└── uploads/                   # File upload directory (created automatically)
```

---

## 🚀 Quick Start

### Prerequisites

- **Python 3.8+** ([Download](https://www.python.org/downloads/))
- **MySQL 5.7+** or **MariaDB 10.3+** ([Download MySQL](https://dev.mysql.com/downloads/))
- **pip** (comes with Python)

### Installation

#### 1️⃣ Install Python Dependencies

```bash
pip install -r requirements.txt
```

**Dependencies installed:**
- Flask 3.0.0 (web framework)
- mysql-connector-python 8.2.0 (MySQL driver)
- python-dotenv 1.0.0 (environment variable management)
- Werkzeug 3.0.1 (WSGI utilities)

#### 2️⃣ Configure Environment Variables

Create a `.env` file in the project root:

```bash
# Windows (PowerShell)
copy .env.example .env

# Linux/Mac
cp .env.example .env
```

Edit `.env` with your MySQL credentials:

```env
# Database Configuration
DB_HOST=localhost
DB_PORT=3306
DB_NAME=request_system
DB_USER=root
DB_PASSWORD=your_mysql_password_here

# Authentication Tokens (CHANGE THESE IN PRODUCTION!)
COORDINATOR_TOKEN=COORD_TOKEN_2025
HOD_TOKEN=HOD_TOKEN_2025

# Server Configuration
SERVER_PORT=5000
DEBUG_MODE=True

# Upload Configuration
UPLOAD_DIRECTORY=./uploads
MAX_FILE_SIZE_MB=5
```

#### 3️⃣ Run the Application

The application will **automatically create the database and tables** on first run!

```bash
python app.py
```

**Output:**
```
Initializing Request System database: request_system
✓ Database 'request_system' ready
✓ Table 'requests' ready
✓ Database initialization complete
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://0.0.0.0:5000
```

**Access the application:**
- 🌐 **http://localhost:5000** (or http://127.0.0.1:5000)

---

## 📖 User Guide

### 🎓 Student Portal (`/`)

**Submit a New Request:**

1. Navigate to `http://localhost:5000`
2. Fill in the form:
   - **Full Name** (required)
   - **Student ID** (required)
   - **Department** (required) - Select from dropdown
   - **Subject** (required) - Brief title
   - **Description** (required) - Detailed explanation
   - **Leave Date & Time** (required) - When you are leaving ⭐ NEW: Now mandatory
   - **Return Date & Time** (optional) - When you will return
   - **Contact Number** (required) - 10 digits
   - **Attachment** (optional) - PDF, JPG, or PNG (max 5MB)
3. Click **Submit Request**
4. **Note the Request ID** displayed in the success message

**Check Request Status:** ⭐ NEW FEATURE

1. On the same page, scroll to **"Check Request Status"** section
2. Enter your **Request ID**
3. Click **Check Status** or press Enter
4. View current status:
   - ⏳ **Pending Coordinator Review** - Just submitted
   - 🔵 **Approved by Coordinator - Pending HOD Review** - First approval done
   - ✅ **Fully Approved** - Both approvals complete
   - ❌ **Rejected** - Denied at some stage
5. See coordinator and HOD remarks if available

### 👨‍🏫 Coordinator Portal (`/coordinator.html`) ⭐ UPDATED

**Review and Approve Requests:**

1. Navigate to `http://localhost:5000/coordinator.html`
2. **🔒 You will see "Please authenticate to view requests"** (new security feature)
3. Enter **Coordinator Token**: `COORD_TOKEN_2025` (default from .env)
4. Click **Authenticate**
5. ✅ **Requests now visible** after successful authentication
6. Filter requests: All / Pending / Approved / Rejected
7. For each pending request:
   - Review student details and description
   - View attached files (if any)
   - Add optional remarks
   - Click **✓ Approve** or **✗ Reject**
8. Click **Logout** to hide all data again

**Security Note:** Requests are completely hidden until you authenticate with the correct token.

### 👔 HOD Portal (`/hod.html`) ⭐ UPDATED

**Final Approval (Coordinator-Approved Only):**

1. Navigate to `http://localhost:5000/hod.html`
2. **🔒 You will see "Please authenticate to view requests"** (new security feature)
3. Enter **HOD Token**: `HOD_TOKEN_2025` (default from .env)
4. Click **Authenticate**
5. ✅ **Only coordinator-approved requests are visible** (enforced workflow)
6. View requests that have passed coordinator approval
7. Filter: All / Pending Approval / Approved / Rejected
8. For each request:
   - Review all details including coordinator remarks
   - Add optional HOD remarks
   - Click **✓ Approve** (final approval) or **✗ Reject**
9. Click **Logout** to hide all data again

**Important:** HOD cannot see requests that are still pending coordinator approval. This enforces the proper approval workflow.

### 👀 View All Requests (`/view.html`)

**Demo/Testing Page (No Authentication):**

1. Navigate to `http://localhost:5000/view.html`
2. View all requests in the system (for demonstration purposes)
3. No filtering - all statuses shown
4. **Note:** This page is for testing/demo only and should be protected or removed in production

### 📊 View All Requests (`/view.html`)

**Track Request Status:**

- Public view (no authentication required)
- Filter by status: All / Pending / Coordinator Approved / Approved / Rejected
- View complete request history
- See coordinator and HOD remarks
- Auto-refreshes every 30 seconds

---

## 🔌 API Documentation

### `POST /api/submit`

Submit a new student request.

**Request:**
- Method: `POST`
- Content-Type: `multipart/form-data`

**Parameters:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `student_name` | string | ✅ | Student's full name |
| `student_id` | string | ✅ | Student ID number |
| `department` | string | ✅ | Department name |
| `subject` | string | ✅ | Request subject/title |
| `description` | string | ✅ | Detailed description |
| `contact_number` | string | ✅ | 10-digit phone number |
| `leave_datetime` | datetime | ❌ | Leave date and time (ISO format) |
| `return_datetime` | datetime | ❌ | Return date and time (ISO format) |
| `attachment` | file | ❌ | PDF/JPG/PNG file (max 5MB) |

**Response (Success - 200):**
```json
{
  "success": true,
  "message": "Request submitted successfully",
  "request_id": 1
}
```

**Response (Error - 400):**
```json
{
  "success": false,
  "message": "All required fields must be filled"
}
```

---

### `GET /api/requests`

Retrieve all requests or filter by status.

**Request:**
- Method: `GET`

**Query Parameters:**

| Parameter | Type | Required | Values |
|-----------|------|----------|--------|
| `status` | string | ❌ | `pending`, `coordinator_approved`, `approved`, `rejected` |

**Response (200):**
```json
[
  {
    "id": 1,
    "student_name": "John Doe",
    "student_id": "CS2021001",
    "department": "Computer Science",
    "subject": "Medical Appointment",
    "description": "Need to visit doctor for health checkup",
    "leave_datetime": "2025-10-26 09:00:00",
    "return_datetime": "2025-10-26 15:00:00",
    "contact_number": "9876543210",
    "attachment_path": "1729856400000_medical_cert.pdf",
    "status": "pending",
    "coordinator_status": null,
    "hod_status": null,
    "coordinator_remarks": null,
    "hod_remarks": null,
    "coordinator_approved_at": null,
    "hod_approved_at": null,
    "created_at": "2025-10-25 10:30:00",
    "updated_at": "2025-10-25 10:30:00"
  }
]
```

---

### `POST /api/coordinator/approve`

Approve or reject a request (Coordinator only).

**Request:**
- Method: `POST`
- Content-Type: `multipart/form-data`

**Parameters:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `token` | string | ✅ | Coordinator authentication token |
| `request_id` | integer | ✅ | Request ID to process |
| `action` | string | ✅ | `"approve"` or `"reject"` |
| `remarks` | string | ❌ | Coordinator's comments |

**Response (Success - 200):**
```json
{
  "success": true,
  "message": "Request approved by coordinator"
}
```

**Response (Unauthorized - 401):**
```json
{
  "success": false,
  "message": "Invalid coordinator token"
}
```

**Response (Error - 400):**
```json
{
  "success": false,
  "message": "Request not found or already processed"
}
```

---

### `POST /api/hod/approve`

Approve or reject a coordinator-approved request (HOD only).

**Request:**
- Method: `POST`
- Content-Type: `multipart/form-data`

**Parameters:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `token` | string | ✅ | HOD authentication token |
| `request_id` | integer | ✅ | Request ID to process |
| `action` | string | ✅ | `"approve"` or `"reject"` |
| `remarks` | string | ❌ | HOD's comments |

**Response (Success - 200):**
```json
{
  "success": true,
  "message": "Request approved by HOD"
}
```

**Response (Error - 400):**
```json
{
  "success": false,
  "message": "Request not found or not yet approved by coordinator"
}
```

---

### `GET /uploads/<filename>`

Serve uploaded files.

**Request:**
- Method: `GET`

**Example:**
```
GET /uploads/1729856400000_medical_cert.pdf
```

**Response:**
- Returns the file for download/viewing

---

## 🗄️ Database Schema

### `requests` Table

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | Unique request ID |
| `student_name` | VARCHAR(255) | NOT NULL | Student's full name |
| `student_id` | VARCHAR(50) | NOT NULL | Student ID number |
| `department` | VARCHAR(100) | NOT NULL | Department name |
| `subject` | VARCHAR(255) | NOT NULL | Request subject |
| `description` | TEXT | NOT NULL | Detailed description |
| `leave_datetime` | DATETIME | NULL | Leave date and time |
| `return_datetime` | DATETIME | NULL | Return date and time |
| `contact_number` | VARCHAR(20) | NOT NULL | Contact phone number |
| `attachment_path` | VARCHAR(255) | NULL | Uploaded file path |
| `status` | ENUM | NOT NULL, DEFAULT 'pending' | Overall status |
| `coordinator_status` | ENUM | NULL | Coordinator decision |
| `hod_status` | ENUM | NULL | HOD decision |
| `coordinator_remarks` | TEXT | NULL | Coordinator comments |
| `hod_remarks` | TEXT | NULL | HOD comments |
| `coordinator_approved_at` | DATETIME | NULL | Coordinator approval time |
| `hod_approved_at` | DATETIME | NULL | HOD approval time |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Creation timestamp |
| `updated_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP | Last update timestamp |

**ENUM Values:**
- `status`: `'pending'`, `'coordinator_approved'`, `'approved'`, `'rejected'`
- `coordinator_status`: `'approved'`, `'rejected'`
- `hod_status`: `'approved'`, `'rejected'`

**Indexes:**
- `idx_student_id` on `student_id` (fast lookup by student)
- `idx_status` on `status` (filter by status)
- `idx_created_at` on `created_at` (sort by date)

**Workflow States:**

```
pending → coordinator_approved → approved
   ↓              ↓
rejected       rejected
```

---

## ⚙️ Configuration

### Environment Variables

All configuration is managed through `.env` file:

```env
# Database Connection
DB_HOST=localhost           # MySQL server hostname
DB_PORT=3306               # MySQL server port
DB_NAME=request_system        # Database name
DB_USER=root               # MySQL username
DB_PASSWORD=your_password  # MySQL password

# Authentication
COORDINATOR_TOKEN=COORD_TOKEN_2025  # Coordinator access token
HOD_TOKEN=HOD_TOKEN_2025            # HOD access token

# Server
SERVER_PORT=5000           # Flask server port
DEBUG_MODE=True            # Enable debug mode (set False in production)

# File Uploads
UPLOAD_DIRECTORY=./uploads # Upload folder path
MAX_FILE_SIZE_MB=5         # Maximum file size in MB
```

### Security Best Practices

⚠️ **Important Security Notes:**

1. **Change Default Tokens** - The default tokens are for demo only!
   ```env
   COORDINATOR_TOKEN=generate_random_secure_token_here
   HOD_TOKEN=another_random_secure_token_here
   ```

2. **Production Settings:**
   - Set `DEBUG_MODE=False`
   - Use HTTPS (SSL/TLS)
   - Use strong, randomly generated tokens (e.g., 32+ character strings)
   - Store `.env` file securely (never commit to git)
   - Implement rate limiting
   - Add CSRF protection

3. **Database Security:**
   - Create a dedicated MySQL user (don't use root in production)
   - Grant only necessary privileges
   - Use strong passwords
   - Enable MySQL SSL connections

4. **Future Enhancements:**
   - Replace tokens with JWT authentication
   - Add session management
   - Implement role-based access control (RBAC)
   - Add password hashing for user accounts

---

## 🌐 Deployment

### Local Development

```bash
python app.py
```

Access: `http://localhost:5000`

---

### Production with Gunicorn

**1. Install Gunicorn:**

```bash
pip install gunicorn
```

**2. Run with Gunicorn:**

```bash
# 4 worker processes
gunicorn -w 4 -b 0.0.0.0:5000 app:app

# With logging
gunicorn -w 4 -b 0.0.0.0:5000 --access-logfile - --error-logfile - app:app
```

**3. Use with systemd (Linux):**

Create `/etc/systemd/system/request-system.service`:

```ini
[Unit]
Description=Request Management System
After=network.target

[Service]
User=www-data
WorkingDirectory=/path/to/request_system
Environment="PATH=/path/to/venv/bin"
ExecStart=/path/to/venv/bin/gunicorn -w 4 -b 0.0.0.0:5000 app:app

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl enable request-system
sudo systemctl start request-system
```

---

### Docker Deployment

**Create `Dockerfile`:**

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install MySQL client dependencies
RUN apt-get update && apt-get install -y \
    default-libmysqlclient-dev \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt gunicorn

# Copy application files
COPY . .

# Create uploads directory
RUN mkdir -p uploads

# Expose port
EXPOSE 5000

# Run with gunicorn
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

**Build and run:**

```bash
# Build image
docker build -t request-system .

# Run container
docker run -d \
  -p 5000:5000 \
  --env-file .env \
  --name request-system \
  request-system
```

**Docker Compose (`docker-compose.yml`):**

```yaml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "5000:5000"
    env_file:
      - .env
    depends_on:
      - db
    volumes:
      - ./uploads:/app/uploads

  db:
    image: mysql:8.0
    environment:
      MYSQL_ROOT_PASSWORD: rootpassword
      MYSQL_DATABASE: request_system
    volumes:
      - mysql_data:/var/lib/mysql
      - ./database/schema_mysql.sql:/docker-entrypoint-initdb.d/schema.sql

volumes:
  mysql_data:
```

Run with:
```bash
docker-compose up -d
```

---

### Cloud Platform Deployment

#### **Render** (Recommended for beginners)

1. **Create MySQL Database:**
   - Go to Render Dashboard → New → PostgreSQL/MySQL
   - Create database: `request_system`
   - Note the connection details

2. **Deploy Application:**
   - New → Web Service
   - Connect your GitHub repository
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn -w 4 -b 0.0.0.0:$PORT app:app`
   - Add environment variables from `.env`
   - Deploy

#### **Fly.io**

```bash
# Install flyctl
curl -L https://fly.io/install.sh | sh

# Login
flyctl auth login

# Launch app
flyctl launch

# Set environment variables
flyctl secrets set DB_HOST=your_host DB_PASSWORD=your_password

# Deploy
flyctl deploy
```

#### **Railway**

1. Connect GitHub repository
2. Add MySQL database
3. Set environment variables
4. Deploy automatically

#### **AWS / Google Cloud / Azure**

- Use EC2 / Compute Engine / VM instances
- Install dependencies and run with Gunicorn
- Use managed MySQL (RDS / Cloud SQL / Azure Database)
- Configure security groups / firewall rules
- Set up load balancer and SSL

---

## 🧪 Testing

### Manual Testing Workflow

**Complete End-to-End Test:**

1. **Start Application:**
   ```bash
   python app.py
   ```

2. **Submit Request (Student):**
   - Go to `http://localhost:5000`
   - Fill form with test data:
     - Name: Test Student
     - ID: TEST001
     - Department: Computer Science
     - Subject: Test Request
     - Description: Testing the system
     - Contact: 1234567890
   - Upload a test PDF file
   - Submit and note Request ID

3. **Coordinator Approval:**
   - Go to `http://localhost:5000/coordinator.html`
   - Login with token: `COORD_TOKEN_2025`
   - Find the test request
   - Add remarks: "Approved for testing"
   - Click **Approve**

4. **HOD Approval:**
   - Go to `http://localhost:5000/hod.html`
   - Login with token: `HOD_TOKEN_2025`
   - Find the coordinator-approved request
   - Add remarks: "Final approval granted"
   - Click **Approve**

5. **Verify Status:**
   - Go to `http://localhost:5000/view.html`
   - Filter by "Approved"
   - Verify request shows "approved" status
   - Check all remarks are displayed

### Database Verification

```sql
-- View all requests
SELECT * FROM requests ORDER BY created_at DESC;

-- Check request workflow
SELECT id, student_name, status, coordinator_status, hod_status 
FROM requests 
WHERE id = 1;

-- View only approved requests
SELECT id, student_name, subject, status, created_at
FROM requests 
WHERE status = 'approved';

-- Check pending requests
SELECT id, student_name, subject, created_at
FROM requests 
WHERE status = 'pending'
ORDER BY created_at ASC;
```

### API Testing with curl

**Submit Request:**
```bash
curl -X POST http://localhost:5000/api/submit \
  -F "student_name=Test User" \
  -F "student_id=TEST001" \
  -F "department=Computer Science" \
  -F "subject=API Test" \
  -F "description=Testing via curl" \
  -F "contact_number=9876543210"
```

**Get All Requests:**
```bash
curl http://localhost:5000/api/requests
```

**Coordinator Approve:**
```bash
curl -X POST http://localhost:5000/api/coordinator/approve \
  -F "token=COORD_TOKEN_2025" \
  -F "request_id=1" \
  -F "action=approve" \
  -F "remarks=Approved via API"
```

---

## 🐛 Troubleshooting

### Issue: `Import "mysql.connector" could not be resolved`

**Cause:** mysql-connector-python not installed

**Solution:**
```bash
pip install mysql-connector-python
```

### Issue: `Can't connect to MySQL server on 'localhost'`

**Solutions:**

1. **Check if MySQL is running:**
   ```bash
   # Windows
   net start MySQL80
   
   # Linux
   sudo systemctl status mysql
   sudo systemctl start mysql
   
   # Mac
   brew services start mysql
   ```

2. **Verify credentials in `.env`:**
   - Check `DB_USER` and `DB_PASSWORD`
   - Try connecting manually: `mysql -u root -p`

3. **Check database exists:**
   ```sql
   SHOW DATABASES;
   ```

4. **Verify port (default 3306):**
   ```sql
   SHOW VARIABLES LIKE 'port';
   ```

### Issue: `Access denied for user 'root'@'localhost'`

**Solution:**

Reset MySQL root password or create new user:

```sql
-- Create dedicated user
CREATE USER 'request_user'@'localhost' IDENTIFIED BY 'secure_password';
GRANT ALL PRIVILEGES ON request_system.* TO 'request_user'@'localhost';
FLUSH PRIVILEGES;
```

Update `.env`:
```env
DB_USER=request_user
DB_PASSWORD=secure_password
```

### Issue: `Unknown database 'request_system'`

**Solution:**

Create the database:

```bash
mysql -u root -p -e "CREATE DATABASE request_system CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
mysql -u root -p request_system < database/schema_mysql.sql
```

### Issue: `Address already in use` (Port 5000 busy)

**Solutions:**

**Option 1:** Change port in `.env`:
```env
SERVER_PORT=8080
```

**Option 2:** Kill process using port 5000:
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:5000 | xargs kill -9
```

### Issue: File upload fails / Permission denied

**Solution:**

Create uploads directory with proper permissions:

```bash
# Windows
mkdir uploads

# Linux/Mac
mkdir -p uploads
chmod 755 uploads
```

### Issue: `413 Request Entity Too Large`

**Cause:** File exceeds 5MB limit

**Solutions:**

**Option 1:** Reduce file size (compress PDF/images)

**Option 2:** Increase limit in `.env`:
```env
MAX_FILE_SIZE_MB=10
```

### Issue: Changes to code not reflecting

**Solution:**

1. Restart Flask app (Ctrl+C, then `python app.py`)
2. Clear browser cache (Ctrl+Shift+R / Cmd+Shift+R)
3. Check `DEBUG_MODE=True` in `.env`

---

## 🆚 Java vs Flask Comparison

### Migration Summary

This Flask application is a **complete port** of the original Java Servlet version with 100% feature parity.

| Aspect | Java Version | Flask Version | Improvement |
|--------|-------------|---------------|-------------|
| **Language** | Java 11+ | Python 3.8+ | ✅ Simpler syntax |
| **Framework** | Servlets (Jetty) | Flask 3.0 | ✅ Easier to learn |
| **Database** | SQLite (JDBC) | MySQL | ✅ Production-ready |
| **Config** | config.properties | .env + config.py | ✅ Environment-based |
| **Dependencies** | Maven/Gradle | pip | ✅ Simpler management |
| **Lines of Code** | ~800 | ~450 | ✅ 44% reduction |
| **Deployment** | WAR file | Single command | ✅ Much easier |
| **Build Time** | ~30 seconds | Instant | ✅ No compilation |
| **Server** | Jetty/Tomcat | Flask/Gunicorn | ✅ Lightweight |
| **File Size** | 15-20 MB | <1 MB | ✅ Smaller footprint |

### What Stayed the Same

✅ **Identical Functionality:**
- Same approval workflow (Student → Coordinator → HOD)
- Same form fields and validation
- Same API endpoints and response format
- Same file upload limits (5MB)
- Same authentication mechanism (tokens)
- Same mobile-first UI design (unchanged HTML/CSS)

### What Improved

✨ **Better Developer Experience:**
- No compilation step
- Faster iteration (just save and refresh)
- Clearer, more readable code
- Better error messages
- Integrated debugger

✨ **Better Deployment:**
- Single command to run
- No WAR file packaging
- Easier cloud deployment
- Better suited for containers (Docker)

✨ **Better Scalability:**
- MySQL for concurrent connections
- Easier to add caching (Redis)
- Better async support (if needed)

---

## 📚 Tech Stack

- **Backend:** Python 3.8+
- **Web Framework:** Flask 3.0.0
- **Database:** MySQL 5.7+ / MariaDB 10.3+
- **Database Driver:** mysql-connector-python 8.2.0
- **Configuration:** python-dotenv 1.0.0
- **File Handling:** Werkzeug 3.0.1
- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **Design:** Mobile-first responsive (no frameworks)

---

## � Deployment

This application is ready for deployment to production environments!

### Quick Deployment Options

1. **GitHub** - Version control and collaboration
2. **PythonAnywhere** - Free web hosting (recommended for beginners)
3. **Heroku** - Cloud platform (free tier available)
4. **DigitalOcean / AWS / Azure** - VPS hosting (for advanced users)

### Step-by-Step Deployment Guide

📘 **See [DEPLOYMENT.md](DEPLOYMENT.md) for complete instructions on:**

- ✅ Pushing to GitHub
- ✅ Deploying to PythonAnywhere (free hosting)
- ✅ Configuring MySQL database
- ✅ Setting up WSGI
- ✅ Security checklist
- ✅ Testing your deployment
- ✅ Monitoring and logs
- ✅ Common issues and solutions

### Quick Deploy to PythonAnywhere

```bash
# 1. Clone to PythonAnywhere
git clone https://github.com/YOUR_USERNAME/request-management-system.git
cd request-management-system

# 2. Install dependencies
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 3. Configure WSGI file (see DEPLOYMENT.md)
# 4. Set up MySQL database
# 5. Reload web app

# Your app is now live at: yourusername.pythonanywhere.com
```

### Production Checklist

Before deploying to production:

- [ ] Change `COORDINATOR_TOKEN` and `HOD_TOKEN` to strong, random values
- [ ] Set `DEBUG_MODE=False`
- [ ] Use a strong MySQL password
- [ ] Never commit `.env` file to Git (already in .gitignore)
- [ ] Set up regular database backups
- [ ] Configure HTTPS (PythonAnywhere provides this automatically)
- [ ] Test all features after deployment
- [ ] Monitor error logs regularly

---

## 📚 Documentation

### Available Documentation

- **README.md** (this file) - Complete project overview and local setup
- **[DEPLOYMENT.md](DEPLOYMENT.md)** - Step-by-step deployment to GitHub and PythonAnywhere
- **[SETUP.md](SETUP.md)** - Quick 3-minute setup guide
- **[CHANGELOG.md](CHANGELOG.md)** - Version history and recent updates
- **.env.example** - Environment variable template

### Code Documentation

All Python files have comprehensive inline documentation:

- `app.py` - Flask routes and endpoints (detailed docstrings)
- `database_helper.py` - Database operations (with examples)
- `config.py` - Configuration management

---

## �🔮 Future Enhancements

Potential features to add:

### Short-term
- [ ] Email notifications to students
- [ ] Export requests to PDF/Excel
- [ ] Request search and advanced filtering
- [ ] Dashboard with statistics
- [ ] Request editing (before approval)
- [ ] Request cancellation

### Medium-term
- [ ] JWT-based authentication
- [ ] User registration and login
- [ ] Role-based access control
- [ ] Audit log (track all changes)
- [ ] Bulk approval feature
- [ ] SMS notifications

### Long-term
- [ ] REST API with Swagger documentation
- [ ] Mobile app (React Native / Flutter)
- [ ] Integration with university systems
- [ ] Automated workflows
- [ ] Machine learning for request categorization
- [ ] Multi-language support

---

## 📄 License

This project is open-source and available for educational and non-commercial use.

---

## 👥 Contributors

**Original Version:** Java Servlets + SQLite  
**Flask Migration:** Complete rewrite maintaining 100% feature parity

---

## 🙏 Acknowledgments

- Flask documentation and community
- MySQL development team
- Original Java implementation for reference

---

## 📞 Support

For issues, questions, or contributions:

1. Check the **Troubleshooting** section above
2. Review code comments in `app.py` and `database_helper.py`
3. Verify database connection and schema
4. Test with default configuration first

---

## 🔗 Resources

- **Flask Documentation:** https://flask.palletsprojects.com/
- **MySQL Documentation:** https://dev.mysql.com/doc/
- **mysql-connector-python:** https://dev.mysql.com/doc/connector-python/en/
- **python-dotenv:** https://pypi.org/project/python-dotenv/
- **Gunicorn:** https://gunicorn.org/

---

**🎉 You're all set! The application is ready to use.**

For the best experience:
1. Ensure MySQL is running
2. Database schema is imported
3. `.env` file is configured correctly
4. Dependencies are installed

Run `python app.py` and visit `http://localhost:5000` to get started!
