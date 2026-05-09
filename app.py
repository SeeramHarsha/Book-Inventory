import os
from flask import Flask, request, jsonify
from dotenv import load_dotenv
from services.gemini_service import GeminiService
from werkzeug.utils import secure_filename
import tempfile

# Load environment variables
load_dotenv()

app = Flask(__name__, static_folder='.', static_url_path='')

# Initialize Gemini Service
# Initialize Gemini Service
try:
    gemini_service = GeminiService()
except Exception as e:
    print(f"Error initializing Gemini Service: {e}")
    gemini_service = None

@app.route('/')
def index():
    return app.send_static_file('index.html')

@app.route('/extract-book', methods=['POST'])
def extract_book():
    if not gemini_service:
        return jsonify({
            "success": False,
            "error": "Gemini Service not initialized. Check API Key."
        }), 500

    # Strictly handle JSON Request (Text Input)
    if not request.is_json:
        return jsonify({
            "success": False,
            "error": "Request must be JSON with a 'text' field."
        }), 400

    data = request.get_json()
    text_content = data.get('text')
    
    if not text_content:
        return jsonify({
            "success": False, 
            "error": "No text provided"
        }), 400
    
    try:
        details = gemini_service.extract_book_details_from_text(text_content)
        return jsonify({
            "success": True, 
            "data": details
        })
    except Exception as e:
        return jsonify({
            "success": False, 
            "error": str(e)
        }), 500

@app.errorhandler(413)
def request_entity_too_large(error):
    return jsonify({
        "success": False,
        "error": "File too large"
    }), 413

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "success": False,
        "error": "Route not found"
    }), 404

@app.errorhandler(Exception)
def handle_exception(e):
    # Log the full error for debugging
    print(f"Server Error: {str(e)}")
    return jsonify({
        "success": False,
        "error": "Internal Server Error. Check server logs."
    }), 500

if __name__ == '__main__':
    # Production ready configuration
    # Note: For real production, use Gunicorn/Waitress
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)), debug=False)
