from flask import Flask, render_template, request, jsonify, send_file
import os
import re
from youtube_transcript_api import YouTubeTranscriptApi
from urllib.parse import urlparse, parse_qs
import tempfile

app = Flask(__name__)

def extract_video_id(url):
    """Extract video ID from YouTube URL"""
    parsed_url = urlparse(url)
    
    # Handle youtu.be URLs
    if parsed_url.hostname == 'youtu.be':
        video_id = parsed_url.path[1:]
        # Remove any query parameters from the path
        if '?' in video_id:
            video_id = video_id.split('?')[0]
        return video_id
    
    # Handle youtube.com URLs
    elif parsed_url.hostname in ['www.youtube.com', 'youtube.com']:
        if parsed_url.path == '/watch':
            query_params = parse_qs(parsed_url.query)
            if 'v' in query_params:
                return query_params['v'][0]
        elif parsed_url.path.startswith('/embed/'):
            return parsed_url.path.split('/')[2]
        elif parsed_url.path.startswith('/v/'):
            return parsed_url.path.split('/')[2]
        elif parsed_url.path.startswith('/shorts/'):
            return parsed_url.path.split('/')[2]
    
    return None

def get_video_title(video_id):
    """Get video title from YouTube (simplified version)"""
    try:
        # This is a simplified approach - in a real app you might want to use youtube-dl or similar
        return f"video_{video_id}"
    except:
        return f"video_{video_id}"

def clean_filename(filename):
    """Clean filename to be safe for filesystem"""
    # Remove or replace invalid characters
    filename = re.sub(r'[<>:"/\\|?*]', '_', filename)
    # Remove extra spaces and limit length
    filename = re.sub(r'\s+', ' ', filename).strip()
    return filename[:100]  # Limit to 100 characters

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/terms')
def terms():
    return render_template('terms.html')

@app.route('/privacy')
def privacy():
    return render_template('privacy.html')

@app.route('/extract', methods=['POST'])
def extract_captions():
    try:
        data = request.get_json()
        youtube_url = data.get('url', '').strip()
        consent = data.get('consent', False)
        content_permission = data.get('content_permission', False)
        
        # Check legal consent
        if not consent or not content_permission:
            return jsonify({'error': 'Legal consent required. Please accept terms and confirm content permission.'}), 403
        
        if not youtube_url:
            return jsonify({'error': 'Please provide a YouTube URL'}), 400
        
        # Extract video ID
        video_id = extract_video_id(youtube_url)
        if not video_id:
            return jsonify({'error': 'Invalid YouTube URL. Please check the URL format.'}), 400
        
        print(f"Extracted video ID: {video_id}")  # Debug log
        
        # Get transcript with better error handling using new API
        try:
            # Create API instance
            api = YouTubeTranscriptApi()
            
            # Try to get transcript
            transcript = api.fetch(video_id)
            
        except Exception as e:
            error_msg = str(e)
            print(f"Transcript API error: {error_msg}")  # Debug log
            
            # Try alternative methods
            try:
                # Try to list available transcripts first
                api = YouTubeTranscriptApi()
                transcript_list = api.list(video_id)
                print(f"Available transcripts: {len(transcript_list)}")
                
                if transcript_list:
                    # Try to get the first available transcript
                    transcript = api.fetch(video_id, transcript_list[0].language_code)
                else:
                    raise Exception("No transcripts available")
                    
            except Exception as e2:
                print(f"Alternative method also failed: {str(e2)}")
                
                # Provide more specific error messages
                if "no element found" in error_msg.lower() or "no element found" in str(e2).lower():
                    return jsonify({'error': 'No captions found for this video. The video may not have captions available, or they may be disabled.'}), 400
                elif "video unavailable" in error_msg.lower():
                    return jsonify({'error': 'Video is unavailable or private.'}), 400
                elif "transcript disabled" in error_msg.lower():
                    return jsonify({'error': 'Captions are disabled for this video.'}), 400
                else:
                    return jsonify({'error': f'Could not extract captions: {error_msg}. Please try a different video that has captions enabled.'}), 400
        
        # Create CC directory if it doesn't exist
        cc_dir = 'CC'
        if not os.path.exists(cc_dir):
            os.makedirs(cc_dir)
        
        # Get video title (simplified)
        video_title = get_video_title(video_id)
        safe_filename = clean_filename(video_title)
        
        # Save transcript to file
        filename = f"{safe_filename}.txt"
        filepath = os.path.join(cc_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            for entry in transcript:
                # Handle both old dict format and new FetchedTranscriptSnippet objects
                if hasattr(entry, 'start'):
                    # New FetchedTranscriptSnippet object
                    start_time = entry.start
                    duration = entry.duration
                    text = entry.text
                else:
                    # Old dict format (fallback)
                    start_time = entry['start']
                    duration = entry['duration']
                    text = entry['text']
                f.write(f"[{start_time:.2f}s] {text}\n")
        
        return jsonify({
            'success': True,
            'filename': filename,
            'message': f'Captions saved to {filepath}',
            'download_url': f'/download/{filename}'
        })
        
    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500

@app.route('/download/<filename>')
def download_file(filename):
    """Download the caption file"""
    try:
        filepath = os.path.join('CC', filename)
        if os.path.exists(filepath):
            return send_file(filepath, as_attachment=True)
        else:
            return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'error': f'Download error: {str(e)}'}), 500

@app.route('/test/<video_id>')
def test_video_id(video_id):
    """Test endpoint to debug video ID extraction"""
    try:
        api = YouTubeTranscriptApi()
        transcript = api.fetch(video_id)
        # Convert first entry to dict format for JSON serialization
        first_entry = None
        if transcript:
            entry = transcript[0]
            if hasattr(entry, 'start'):
                # New FetchedTranscriptSnippet object
                first_entry = {
                    'start': entry.start,
                    'duration': entry.duration,
                    'text': entry.text
                }
            else:
                # Old dict format
                first_entry = entry
        
        return jsonify({
            'success': True,
            'video_id': video_id,
            'transcript_length': len(transcript),
            'first_entry': first_entry
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'video_id': video_id,
            'error': str(e)
        })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
