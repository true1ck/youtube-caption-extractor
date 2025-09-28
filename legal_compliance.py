"""
Legal Compliance Module for YouTube Caption Extractor
Add this to your app.py for enterprise legal compliance
"""

from flask import request, jsonify, session
from datetime import datetime, timedelta
import logging
import os

# Configure compliance logging
logging.basicConfig(
    filename='compliance.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

class LegalCompliance:
    """Handle legal compliance for caption extraction"""
    
    def __init__(self, app):
        self.app = app
        self.setup_logging()
    
    def setup_logging(self):
        """Setup compliance logging"""
        self.logger = logging.getLogger('compliance')
        handler = logging.FileHandler('compliance.log')
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        handler.setFormatter(formatter)
        self.logger.addHandler(handler)
    
    def check_user_consent(self, request_data):
        """Check if user has provided legal consent"""
        consent = request_data.get('consent', False)
        content_permission = request_data.get('content_permission', False)
        
        if not consent or not content_permission:
            return False, "Legal consent required"
        
        return True, "Consent verified"
    
    def log_extraction_attempt(self, user_ip, video_id, success, error=None):
        """Log extraction attempts for compliance"""
        log_data = {
            'timestamp': datetime.now().isoformat(),
            'user_ip': user_ip,
            'video_id': video_id,
            'success': success,
            'error': error
        }
        self.logger.info(f"Extraction attempt: {log_data}")
    
    def check_rate_limit(self, user_ip):
        """Basic rate limiting (implement proper rate limiting in production)"""
        # This is a simple example - use Flask-Limiter in production
        return True
    
    def validate_video_permissions(self, video_id, user_email):
        """Validate if user has permission to extract from this video"""
        # Implement your permission checking logic here
        # This could check against a database of approved videos
        # Or verify the user owns the content
        
        # Example: Check if it's a company-owned video
        company_channels = [
            'UC_your_company_channel_id',
            'UC_another_company_channel_id'
        ]
        
        # For now, allow all videos but log the attempt
        self.logger.info(f"Permission check: {video_id} by {user_email}")
        return True, "Permission granted"
    
    def cleanup_old_files(self):
        """Remove files older than 30 days for data retention compliance"""
        cc_dir = 'CC'
        if not os.path.exists(cc_dir):
            return
        
        current_time = datetime.now()
        deleted_count = 0
        
        for filename in os.listdir(cc_dir):
            filepath = os.path.join(cc_dir, filename)
            if os.path.isfile(filepath):
                file_age = current_time - datetime.fromtimestamp(os.path.getctime(filepath))
                if file_age > timedelta(days=30):
                    try:
                        os.remove(filepath)
                        deleted_count += 1
                        self.logger.info(f"Deleted old file: {filename}")
                    except Exception as e:
                        self.logger.error(f"Failed to delete {filename}: {e}")
        
        if deleted_count > 0:
            self.logger.info(f"Data retention cleanup: {deleted_count} files deleted")

def add_legal_safeguards(app):
    """Add legal safeguards to the Flask app"""
    compliance = LegalCompliance(app)
    
    @app.before_request
    def before_request():
        """Log all requests for compliance"""
        compliance.logger.info(f"Request: {request.method} {request.path} from {request.remote_addr}")
    
    @app.route('/legal/consent', methods=['POST'])
    def handle_consent():
        """Handle user consent for legal compliance"""
        data = request.get_json()
        consent = data.get('consent', False)
        content_permission = data.get('content_permission', False)
        
        if consent and content_permission:
            session['legal_consent'] = True
            session['consent_timestamp'] = datetime.now().isoformat()
            return jsonify({'success': True, 'message': 'Consent recorded'})
        else:
            return jsonify({'error': 'Full consent required'}), 400
    
    @app.route('/legal/status')
    def legal_status():
        """Check legal compliance status"""
        return jsonify({
            'consent_given': session.get('legal_consent', False),
            'consent_timestamp': session.get('consent_timestamp'),
            'rate_limit_ok': compliance.check_rate_limit(request.remote_addr)
        })
    
    return compliance

# Example usage in your main app.py:
"""
from legal_compliance import add_legal_safeguards

# Add this after creating your Flask app
compliance = add_legal_safeguards(app)

# Then modify your extract_captions function:
@app.route('/extract', methods=['POST'])
def extract_captions():
    # Check legal consent first
    if not session.get('legal_consent'):
        return jsonify({'error': 'Legal consent required. Please accept terms and confirm content permission.'}), 403
    
    # Your existing extraction code...
    # Add compliance logging:
    compliance.log_extraction_attempt(
        request.remote_addr, 
        video_id, 
        success=True
    )
"""
