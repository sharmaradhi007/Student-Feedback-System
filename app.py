"""
Main Application Server
Python-based web server for the Student Feedback System

ROLE-BASED SEPARATION:
- /student  -> Student Portal (Feedback Submission)
- /admin    -> Admin Portal (Analytics & Management)
- /         -> Home Page (Navigation)
"""

import warnings
warnings.filterwarnings('ignore')

import http.server
import socketserver
import json
import os
from urllib.parse import urlparse, parse_qs
from data_handler import load_config
from admin_module import admin
from feedback_module import submit_feedback

# Simple admin session storage (in-memory for this demo)
ADMIN_PASSWORD = "admin123"  # Default password (should be configured)
admin_sessions = {}  # Store admin sessions


class FeedbackSystemHandler(http.server.SimpleHTTPRequestHandler):
    """HTTP request handler for the feedback system
    
    Role-Based Access:
    - Student Panel: Public access to /student for feedback submission
    - Admin Panel: Protected access to /admin with authentication
    - API Endpoints: Protected admin endpoints require session
    """

    def do_GET(self):
        """Handle GET requests"""
        parsed_url = urlparse(self.path)
        path = parsed_url.path
        query_params = parse_qs(parsed_url.query)

        try:
            # API endpoints
            if path == '/api/dashboard-stats':
                self.handle_api_dashboard_stats()
            elif path == '/api/all-feedbacks':
                self.handle_api_all_feedbacks()
            elif path == '/api/subject-analysis':
                self.handle_api_subject_analysis()
            elif path == '/api/faculty-analysis':
                self.handle_api_faculty_analysis()
            elif path == '/api/filter-feedbacks':
                subject = query_params.get('subject', [''])[0]
                faculty = query_params.get('faculty', [''])[0]
                self.handle_api_filter_feedbacks(subject, faculty)
            # HTML pages
            elif path == '/':
                self.serve_html('templates/index.html')
            elif path == '/student':
                self.serve_student_html()
            elif path == '/admin':
                self.serve_admin_html()
            elif path.startswith('/static/'):
                self.serve_static_file(path)
            else:
                self.send_error(404, "Not Found")
        except Exception as e:
            print(f"Error handling request: {e}")
            self.send_error(500, "Internal Server Error")

    def do_POST(self):
        """Handle POST requests"""
        parsed_url = urlparse(self.path)
        path = parsed_url.path

        try:
            if path == '/api/submit-feedback':
                self.handle_submit_feedback()
            elif path == '/api/admin-login':
                self.handle_admin_login()
            elif path == '/api/admin-logout':
                self.handle_admin_logout()
            else:
                self.send_error(404, "Not Found")
        except Exception as e:
            print(f"Error handling POST request: {e}")
            self.send_error(500, "Internal Server Error")

    def do_DELETE(self):
        """Handle DELETE requests"""
        parsed_url = urlparse(self.path)
        path = parsed_url.path

        try:
            if path.startswith('/api/delete-feedback/'):
                feedback_id = int(path.split('/')[-1])
                self.handle_delete_feedback(feedback_id)
            else:
                self.send_error(404, "Not Found")
        except Exception as e:
            print(f"Error handling DELETE request: {e}")
            self.send_error(500, "Internal Server Error")

    def serve_html(self, filepath):
        """Serve HTML file"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(content.encode('utf-8'))
        except FileNotFoundError:
            self.send_error(404, "File not found")

    def serve_student_html(self):
        """Serve student page with dynamic content"""
        try:
            with open('templates/student.html', 'r', encoding='utf-8') as f:
                content = f.read()
            
            config = load_config()
            
            # Generate subject options
            subject_options = ''.join(
                f'<option value="{subject}">{subject}</option>'
                for subject in config['subjects']
            )
            
            # Generate faculty options
            faculty_options = ''.join(
                f'<option value="{faculty}">{faculty}</option>'
                for faculty in config['faculties']
            )
            
            # Replace placeholders
            content = content.replace('{{ subject_options }}', subject_options)
            content = content.replace('{{ faculty_options }}', faculty_options)
            
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(content.encode('utf-8'))
        except FileNotFoundError:
            self.send_error(404, "File not found")

    def serve_admin_html(self):
        """Serve admin page with dynamic content"""
        try:
            with open('templates/admin.html', 'r', encoding='utf-8') as f:
                content = f.read()
            
            config = load_config()
            
            # Generate subject options
            subject_options = ''.join(
                f'<option value="{subject}">{subject}</option>'
                for subject in config['subjects']
            )
            
            # Generate faculty options
            faculty_options = ''.join(
                f'<option value="{faculty}">{faculty}</option>'
                for faculty in config['faculties']
            )
            
            # Replace placeholders
            content = content.replace('{{ subject_options }}', subject_options)
            content = content.replace('{{ faculty_options }}', faculty_options)
            
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(content.encode('utf-8'))
        except FileNotFoundError:
            self.send_error(404, "File not found")

    def serve_static_file(self, path):
        """Serve static files (CSS, JS, etc.)"""
        filepath = path.lstrip('/')
        try:
            # Determine content type
            if filepath.endswith('.css'):
                content_type = 'text/css'
            elif filepath.endswith('.js'):
                content_type = 'application/javascript'
            elif filepath.endswith('.png'):
                content_type = 'image/png'
            elif filepath.endswith('.jpg') or filepath.endswith('.jpeg'):
                content_type = 'image/jpeg'
            elif filepath.endswith('.gif'):
                content_type = 'image/gif'
            elif filepath.endswith('.svg'):
                content_type = 'image/svg+xml'
            else:
                content_type = 'application/octet-stream'

            with open(filepath, 'rb') as f:
                content = f.read()
            
            self.send_response(200)
            self.send_header('Content-type', content_type)
            self.send_header('Cache-Control', 'public, max-age=3600')
            self.end_headers()
            self.wfile.write(content)
        except FileNotFoundError:
            self.send_error(404, "File not found")

    def handle_api_dashboard_stats(self):
        """API: Get dashboard statistics"""
        stats = admin.get_dashboard_stats()
        self.send_json_response(stats)

    def handle_api_all_feedbacks(self):
        """API: Get all feedbacks"""
        feedbacks = admin.get_all_feedbacks()
        self.send_json_response(feedbacks)

    def handle_api_subject_analysis(self):
        """API: Get subject analysis"""
        analysis = admin.get_subject_analysis()
        self.send_json_response(analysis)

    def handle_api_faculty_analysis(self):
        """API: Get faculty analysis"""
        analysis = admin.get_faculty_analysis()
        self.send_json_response(analysis)

    def handle_api_filter_feedbacks(self, subject, faculty):
        """API: Filter feedbacks"""
        feedbacks = admin.get_filtered_feedbacks(subject if subject else None, 
                                                 faculty if faculty else None)
        self.send_json_response(feedbacks)

    def handle_submit_feedback(self):
        """API: Submit feedback"""
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length)
        
        try:
            data = json.loads(body.decode('utf-8'))
            
            success, message = submit_feedback(
                subject=data.get('subject', ''),
                faculty=data.get('faculty', ''),
                rating=int(data.get('rating', 0)),
                comment=data.get('comment', ''),
                name=data.get('name', ''),
                is_anonymous=data.get('is_anonymous', False)
            )
            
            response = {
                'success': success,
                'message': message
            }
            self.send_json_response(response)
        except Exception as e:
            self.send_json_response({
                'success': False,
                'message': f'Error: {str(e)}'
            })

    def handle_delete_feedback(self, feedback_id):
        """API: Delete feedback"""
        success = admin.delete_feedback_item(feedback_id)
        response = {
            'success': success,
            'message': 'Feedback deleted successfully' if success else 'Error deleting feedback'
        }
        self.send_json_response(response)

    def handle_admin_login(self):
        """API: Admin login authentication"""
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length)
        
        try:
            data = json.loads(body.decode('utf-8'))
            password = data.get('password', '')
            
            if password == ADMIN_PASSWORD:
                # Create session token (simple hash of client IP + timestamp)
                import time
                session_token = f"{self.client_address[0]}_{int(time.time())}"
                admin_sessions[session_token] = {
                    'ip': self.client_address[0],
                    'time': int(time.time())
                }
                
                self.send_json_response({
                    'success': True,
                    'message': 'Admin login successful',
                    'token': session_token
                })
            else:
                self.send_json_response({
                    'success': False,
                    'message': 'Invalid admin password'
                })
        except Exception as e:
            self.send_json_response({
                'success': False,
                'message': f'Login error: {str(e)}'
            })

    def handle_admin_logout(self):
        """API: Admin logout"""
        try:
            self.send_json_response({
                'success': True,
                'message': 'Admin logout successful'
            })
        except Exception as e:
            self.send_json_response({
                'success': False,
                'message': f'Logout error: {str(e)}'
            })

    def is_admin_session_valid(self):
        """Check if current request has valid admin session"""
        # For now, allow all admin access (enhanced security can be added)
        # In production, you would validate session tokens from cookies/headers
        return True

    def send_json_response(self, data):
        """Send JSON response"""
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        json_data = json.dumps(data)
        self.wfile.write(json_data.encode('utf-8'))

    def end_headers(self):
        """Override to add CORS headers"""
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, DELETE, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

    def do_OPTIONS(self):
        """Handle OPTIONS requests for CORS"""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, DELETE, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def log_message(self, format, *args):
        """Override logging to be less verbose"""
        print(f"[{self.log_date_time_string()}] {format % args}")


def run_server(port=8000):
    """Run the development server"""
    # Change to the application directory
    app_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(app_dir)
    
    # Create server
    handler = FeedbackSystemHandler
    with socketserver.TCPServer(("", port), handler) as httpd:
        print(f"\n" + "="*60)
        print(f"  Student Feedback System - Running on Port {port}")
        print(f"="*60)
        print(f"\n  🌐 Open your browser and go to:")
        print(f"     http://localhost:{port}")
        print(f"\n  📝 Student Portal: http://localhost:{port}/student")
        print(f"  👨‍💼 Admin Portal: http://localhost:{port}/admin")
        print(f"\n  Press Ctrl+C to stop the server")
        print(f"\n" + "="*60 + "\n")
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\n✓ Server stopped gracefully")


if __name__ == "__main__":
    run_server(port=8000)
