# Legal Compliance Guide for YouTube Caption Extractor

## 🛡️ How to Use This App Legally in Enterprise

### 1. **Content Creator Permission Strategy**

#### **Option A: Direct Permission (Most Legal)**
```python
# Add to your app.py
def check_content_permissions(video_id, user_email):
    """
    Check if user has permission to extract captions from specific videos
    """
    # Implement your permission tracking system
    # This could be a database of approved videos
    # Or integration with content creator agreements
    pass
```

#### **Option B: Public Domain Content Only**
- Only extract from videos with Creative Commons licenses
- Use YouTube's filter for CC-licensed content
- Implement automatic license checking

#### **Option C: Internal Content Only**
- Restrict to company-owned YouTube channels
- Use private/internal video content only
- Implement domain restrictions

### 2. **YouTube Terms of Service Compliance**

#### **Rate Limiting Implementation**
```python
# Add to app.py
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app,
    key_func=get_remote_address,
    default_limits=["100 per hour", "10 per minute"]
)

@app.route('/extract', methods=['POST'])
@limiter.limit("5 per minute")  # Limit extraction attempts
def extract_captions():
    # Your existing code
    pass
```

#### **User Agent and Headers**
```python
# Add proper headers to respect YouTube's robots.txt
import requests

def create_youtube_session():
    session = requests.Session()
    session.headers.update({
        'User-Agent': 'YourCompany-CaptionExtractor/1.0 (Educational Use)',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
        'Accept-Encoding': 'gzip, deflate',
        'Connection': 'keep-alive',
    })
    return session
```

### 3. **Data Protection Compliance (GDPR/CCPA)**

#### **User Consent Implementation**
```python
# Add to templates/index.html
<div class="consent-section">
    <h3>Legal Consent</h3>
    <label>
        <input type="checkbox" id="consentCheckbox" required>
        I agree to the <a href="/terms" target="_blank">Terms of Service</a> and 
        <a href="/privacy" target="_blank">Privacy Policy</a>
    </label>
    <label>
        <input type="checkbox" id="contentPermission" required>
        I confirm I have permission to extract captions from this video
    </label>
</div>
```

#### **Data Retention Policy**
```python
# Add to app.py
import os
from datetime import datetime, timedelta

def cleanup_old_files():
    """Remove files older than 30 days"""
    cc_dir = 'CC'
    if os.path.exists(cc_dir):
        for filename in os.listdir(cc_dir):
            filepath = os.path.join(cc_dir, filename)
            if os.path.isfile(filepath):
                file_age = datetime.now() - datetime.fromtimestamp(os.path.getctime(filepath))
                if file_age > timedelta(days=30):
                    os.remove(filepath)
                    print(f"Deleted old file: {filename}")
```

### 4. **Enterprise Safeguards**

#### **Authentication System**
```python
# Add to app.py
from flask_login import LoginManager, UserMixin, login_required, current_user

login_manager = LoginManager()
login_manager.init_app(app)

class User(UserMixin):
    def __init__(self, id, email, company):
        self.id = id
        self.email = email
        self.company = company

@login_manager.user_loader
def load_user(user_id):
    # Load user from your database
    return User(user_id, "user@company.com", "YourCompany")

@app.route('/extract', methods=['POST'])
@login_required
def extract_captions():
    # Your existing code with user tracking
    pass
```

#### **Audit Logging**
```python
# Add to app.py
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(
    filename='caption_extractor.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def log_extraction_attempt(user_id, video_id, success, error=None):
    """Log all extraction attempts for compliance"""
    log_data = {
        'user_id': user_id,
        'video_id': video_id,
        'timestamp': datetime.now().isoformat(),
        'success': success,
        'error': error
    }
    logging.info(f"Extraction attempt: {log_data}")
```

### 5. **Legal Documentation**

#### **Terms of Service**
```html
<!-- Add to templates/terms.html -->
<!DOCTYPE html>
<html>
<head>
    <title>Terms of Service - Caption Extractor</title>
</head>
<body>
    <h1>Terms of Service</h1>
    <h2>1. Permitted Use</h2>
    <ul>
        <li>Internal company use only</li>
        <li>Educational and research purposes</li>
        <li>Accessibility improvements</li>
    </ul>
    
    <h2>2. Prohibited Use</h2>
    <ul>
        <li>Commercial content processing without permission</li>
        <li>Mass content scraping</li>
        <li>Violation of content creator rights</li>
    </ul>
    
    <h2>3. User Responsibilities</h2>
    <ul>
        <li>Obtain permission from content creators</li>
        <li>Comply with YouTube's Terms of Service</li>
        <li>Respect intellectual property rights</li>
    </ul>
</body>
</html>
```

#### **Privacy Policy**
```html
<!-- Add to templates/privacy.html -->
<!DOCTYPE html>
<html>
<head>
    <title>Privacy Policy - Caption Extractor</title>
</head>
<body>
    <h1>Privacy Policy</h1>
    <h2>Data Collection</h2>
    <p>We collect:</p>
    <ul>
        <li>YouTube URLs for processing</li>
        <li>User authentication information</li>
        <li>Usage logs for compliance</li>
    </ul>
    
    <h2>Data Retention</h2>
    <p>Caption files are automatically deleted after 30 days.</p>
    
    <h2>Data Protection</h2>
    <p>All data is processed in compliance with GDPR and CCPA.</p>
</body>
</html>
```

### 6. **Implementation Checklist**

#### **Phase 1: Basic Legal Compliance**
- [ ] Add user consent checkboxes
- [ ] Implement rate limiting
- [ ] Create Terms of Service page
- [ ] Create Privacy Policy page
- [ ] Add audit logging

#### **Phase 2: Enterprise Features**
- [ ] Implement user authentication
- [ ] Add company domain restrictions
- [ ] Create data retention policies
- [ ] Add compliance monitoring

#### **Phase 3: Advanced Legal Safeguards**
- [ ] Content creator permission system
- [ ] License checking for Creative Commons
- [ ] Legal review documentation
- [ ] Compliance reporting tools

### 7. **Legal Recommendations by Use Case**

#### **Internal Company Use (Safest)**
```python
# Restrict to company domains
ALLOWED_DOMAINS = ['@yourcompany.com', '@subsidiary.com']

def check_user_domain(email):
    return any(email.endswith(domain) for domain in ALLOWED_DOMAINS)
```

#### **Educational Use**
```python
# Add educational disclaimer
EDUCATIONAL_DISCLAIMER = """
This tool is for educational purposes only.
Users must comply with all applicable laws and regulations.
"""
```

#### **Research Use**
```python
# Add research compliance
def log_research_use(video_id, research_purpose):
    """Log research usage for academic compliance"""
    logging.info(f"Research use: {video_id} - {research_purpose}")
```

### 8. **Emergency Safeguards**

#### **Kill Switch Implementation**
```python
# Add to app.py
EMERGENCY_DISABLE = False

@app.route('/extract', methods=['POST'])
def extract_captions():
    if EMERGENCY_DISABLE:
        return jsonify({'error': 'Service temporarily disabled for legal review'}), 503
    # Your existing code
```

#### **Compliance Monitoring**
```python
# Add to app.py
def check_compliance_status():
    """Check if service should be disabled for legal reasons"""
    # Implement your compliance checking logic
    return True  # Return False to disable service
```

## 🎯 **Quick Start Legal Implementation**

1. **Add these files to your project:**
   - `templates/terms.html`
   - `templates/privacy.html`
   - `legal_compliance.py`

2. **Update your main app.py with:**
   - Rate limiting
   - User consent
   - Audit logging
   - Data retention

3. **Create legal documentation:**
   - Terms of Service
   - Privacy Policy
   - User agreements

4. **Implement safeguards:**
   - Authentication
   - Domain restrictions
   - Compliance monitoring

This approach ensures your application is legally compliant while maintaining its functionality!
