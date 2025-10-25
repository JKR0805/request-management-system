"""
Flask Request Management System
Handles student gate pass request submissions with coordinator and HOD approval workflow.
"""

from flask import Flask, request, jsonify, send_from_directory, render_template
from werkzeug.utils import secure_filename
import os
from datetime import datetime
import mysql.connector
from mysql.connector import Error
import config
from database_helper import DatabaseHelper

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = config.MAX_FILE_SIZE_MB * 1024 * 1024  # File size limit
app.config['UPLOAD_FOLDER'] = config.UPLOAD_DIRECTORY

# Initialize database helper
db_helper = DatabaseHelper()

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)


def allowed_file(filename):
    """Check if file extension is allowed."""
    ALLOWED_EXTENSIONS = {'pdf', 'jpg', 'jpeg', 'png'}
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/')
def index():
    """Serve the main student submission page."""
    return render_template('index.html')


@app.route('/coordinator.html')
def coordinator():
    """Serve the coordinator portal page."""
    return render_template('coordinator.html')


@app.route('/hod.html')
def hod():
    """Serve the HOD portal page."""
    return render_template('hod.html')


@app.route('/view.html')
def view():
    """Serve the view all requests page."""
    return render_template('view.html')


@app.route('/api/submit', methods=['POST'])
def submit_request():
    """
    Handle student request submission.
    Endpoint: POST /api/submit
    Accepts multipart form data with optional file upload.
    """
    try:
        # Extract form data
        student_name = request.form.get('student_name', '').strip()
        student_id = request.form.get('student_id', '').strip()
        department = request.form.get('department', '').strip()
        subject = request.form.get('subject', '').strip()
        description = request.form.get('description', '').strip()
        leave_datetime = request.form.get('leave_datetime', '').strip()
        return_datetime = request.form.get('return_datetime', '').strip()
        contact_number = request.form.get('contact_number', '').strip()

        # Debug logging
        print(f"Received request - Name: {student_name}, ID: {student_id}")

        # Validate required fields (leave_datetime is required, return_datetime is optional)
        if not all([student_name, student_id, department, subject, description, leave_datetime, contact_number]):
            missing_fields = []
            if not student_name: missing_fields.append('student_name')
            if not student_id: missing_fields.append('student_id')
            if not department: missing_fields.append('department')
            if not subject: missing_fields.append('subject')
            if not description: missing_fields.append('description')
            if not leave_datetime: missing_fields.append('leave_datetime')
            if not contact_number: missing_fields.append('contact_number')
            
            print(f"Missing fields: {', '.join(missing_fields)}")
            return jsonify({
                'success': False,
                'message': 'All required fields must be filled (including leave date/time)'
            }), 400

        # Handle file upload (optional)
        attachment_path = None
        if 'attachment' in request.files:
            file = request.files['attachment']
            if file and file.filename and allowed_file(file.filename):
                # Generate unique filename to avoid conflicts
                filename = secure_filename(file.filename)
                unique_filename = f"{int(datetime.now().timestamp() * 1000)}_{filename}"
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
                file.save(filepath)
                attachment_path = unique_filename
                print(f"File uploaded: {filepath}")

        # Create request in database
        params = {
            'student_name': student_name,
            'student_id': student_id,
            'department': department,
            'subject': subject,
            'description': description,
            'leave_datetime': leave_datetime,  # Required field
            'return_datetime': return_datetime if return_datetime else None,  # Optional field
            'contact_number': contact_number,
            'attachment_path': attachment_path
        }

        request_id = db_helper.create_request(params)

        if request_id > 0:
            return jsonify({
                'success': True,
                'message': 'Request submitted successfully',
                'request_id': request_id
            }), 200
        else:
            return jsonify({
                'success': False,
                'message': 'Failed to create request'
            }), 500

    except Exception as e:
        print(f"Error in submit_request: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({
            'success': False,
            'message': f'Server error: {str(e)}'
        }), 500


@app.route('/api/requests', methods=['GET'])
def list_requests():
    """
    Retrieve requests.
    Endpoint: GET /api/requests
    Optional query parameter: status (pending, coordinator_approved, approved, rejected)
    """
    try:
        status = request.args.get('status', '').strip()
        
        if status:
            requests_list = db_helper.get_requests_by_status(status)
        else:
            requests_list = db_helper.get_all_requests()

        return jsonify(requests_list), 200

    except Exception as e:
        print(f"Error in list_requests: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': 'Server error'}), 500


@app.route('/api/request/<int:request_id>', methods=['GET'])
def get_request_status(request_id):
    """
    Retrieve a specific request by ID for student status lookup.
    Endpoint: GET /api/request/<id>
    No authentication required - students can check their own requests.
    """
    try:
        request_data = db_helper.get_request_by_id(request_id)
        
        if request_data:
            return jsonify({
                'success': True,
                'request': request_data
            }), 200
        else:
            return jsonify({
                'success': False,
                'message': 'Request not found'
            }), 404

    except Exception as e:
        print(f"Error in get_request_status: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({
            'success': False,
            'message': f'Server error: {str(e)}'
        }), 500


@app.route('/api/coordinator/approve', methods=['POST'])
def coordinator_approve():
    """
    Handle coordinator approval/rejection of requests.
    Endpoint: POST /api/coordinator/approve
    Requires coordinator token for authentication.
    """
    try:
        # Read parameters from form data
        token = request.form.get('token', '').strip()
        request_id_str = request.form.get('request_id', '').strip()
        action = request.form.get('action', '').strip()
        remarks = request.form.get('remarks', '').strip()

        # Debug logging
        print("\n" + "="*50)
        print("COORDINATOR APPROVAL REQUEST")
        print("="*50)
        print(f"Token received: {'[PRESENT]' if token else '[MISSING]'}")
        print(f"Token valid: {config.is_valid_coordinator_token(token)}")
        print(f"Request ID: {request_id_str}")
        print(f"Action: {action}")
        print(f"Remarks: {remarks}")
        print("="*50 + "\n")

        # Validate token
        if not config.is_valid_coordinator_token(token):
            print("❌ Invalid coordinator token!")
            return jsonify({
                'success': False,
                'message': 'Invalid coordinator token'
            }), 401

        # Validate parameters
        if not request_id_str or not action:
            print("❌ Missing required parameters")
            return jsonify({
                'success': False,
                'message': 'request_id and action are required'
            }), 400

        try:
            request_id = int(request_id_str)
        except ValueError:
            print("❌ Invalid request_id format")
            return jsonify({
                'success': False,
                'message': 'Invalid request_id'
            }), 400

        approved = action.lower() == 'approve'

        if not remarks:
            remarks = 'Approved by coordinator' if approved else 'Rejected by coordinator'

        # Update database
        print(f"📝 Updating database: request_id={request_id}, approved={approved}")
        success = db_helper.update_coordinator_status(request_id, approved, remarks)

        if success:
            action_text = 'approved' if approved else 'rejected'
            print(f"✅ Request {request_id} {action_text} successfully")
            return jsonify({
                'success': True,
                'message': f'Request {action_text} by coordinator'
            }), 200
        else:
            print(f"❌ Failed to update request {request_id}")
            return jsonify({
                'success': False,
                'message': 'Request not found or already processed'
            }), 400

    except Exception as e:
        print(f"❌ Error in coordinator_approve: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({
            'success': False,
            'message': f'Server error: {str(e)}'
        }), 500


@app.route('/api/hod/approve', methods=['POST'])
def hod_approve():
    """
    Handle HOD approval/rejection of requests.
    Endpoint: POST /api/hod/approve
    Requires HOD token for authentication.
    """
    try:
        # Read parameters from form data
        token = request.form.get('token', '').strip()
        request_id_str = request.form.get('request_id', '').strip()
        action = request.form.get('action', '').strip()
        remarks = request.form.get('remarks', '').strip()

        # Debug logging
        print("\n" + "="*50)
        print("HOD APPROVAL REQUEST")
        print("="*50)
        print(f"Token received: {'[PRESENT]' if token else '[MISSING]'}")
        print(f"Token valid: {config.is_valid_hod_token(token)}")
        print(f"Request ID: {request_id_str}")
        print(f"Action: {action}")
        print(f"Remarks: {remarks}")
        print("="*50 + "\n")

        # Validate token
        if not config.is_valid_hod_token(token):
            print("❌ Invalid HOD token!")
            return jsonify({
                'success': False,
                'message': 'Invalid HOD token'
            }), 401

        # Validate parameters
        if not request_id_str or not action:
            print("❌ Missing required parameters")
            return jsonify({
                'success': False,
                'message': 'request_id and action are required'
            }), 400

        try:
            request_id = int(request_id_str)
        except ValueError:
            print("❌ Invalid request_id format")
            return jsonify({
                'success': False,
                'message': 'Invalid request_id'
            }), 400

        approved = action.lower() == 'approve'

        if not remarks:
            remarks = 'Approved by HOD' if approved else 'Rejected by HOD'

        # Update database
        print(f"📝 Updating database: request_id={request_id}, approved={approved}")
        success = db_helper.update_hod_status(request_id, approved, remarks)

        if success:
            action_text = 'approved' if approved else 'rejected'
            print(f"✅ Request {request_id} {action_text} successfully by HOD")
            return jsonify({
                'success': True,
                'message': f'Request {action_text} by HOD'
            }), 200
        else:
            print(f"❌ Failed to update request {request_id}")
            return jsonify({
                'success': False,
                'message': 'Request not found or not yet approved by coordinator'
            }), 400

    except Exception as e:
        print(f"❌ Error in hod_approve: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({
            'success': False,
            'message': f'Server error: {str(e)}'
        }), 500


@app.route('/uploads/<filename>')
def uploaded_file(filename):
    """Serve uploaded files."""
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)


if __name__ == '__main__':
    # Run Flask development server
    app.run(
        host='0.0.0.0',
        port=config.SERVER_PORT,
        debug=config.DEBUG_MODE
    )
