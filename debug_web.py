#!/usr/bin/env python3
"""
Debug version of the web interface with detailed logging.
"""

from flask import Flask, render_template, request, jsonify, flash, redirect, url_for
import os
import tempfile
from werkzeug.utils import secure_filename
from app import analyze_resume
import logging
import traceback

# Configure detailed logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.secret_key = 'debug-secret-key'

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf', 'docx', 'doc'}
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_CONTENT_LENGTH

# Create upload directory if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    """Check if the uploaded file has an allowed extension."""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    """Main page with upload form."""
    logger.info("Main page accessed")
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    """Handle file upload and analysis with detailed debugging."""
    logger.info("=== ANALYZE REQUEST RECEIVED ===")
    
    try:
        # Log request details
        logger.info(f"Request method: {request.method}")
        logger.info(f"Request files: {list(request.files.keys())}")
        logger.info(f"Request form: {list(request.form.keys())}")
        logger.info(f"Content type: {request.content_type}")
        
        # Check if files were uploaded
        if 'resume' not in request.files:
            logger.error("No resume file in request")
            flash('No resume file uploaded', 'error')
            return redirect(url_for('index'))
        
        resume_file = request.files['resume']
        job_description = request.form.get('job_description', '').strip()
        
        logger.info(f"Resume filename: '{resume_file.filename}'")
        logger.info(f"Resume content type: {resume_file.content_type}")
        logger.info(f"Job description length: {len(job_description)}")
        logger.info(f"Job description preview: {job_description[:100]}...")
        
        # Validate inputs
        if not resume_file.filename or resume_file.filename == '':
            logger.error("Empty filename")
            flash('No resume file selected', 'error')
            return redirect(url_for('index'))
        
        if not job_description:
            logger.error("Empty job description")
            flash('Job description is required', 'error')
            return redirect(url_for('index'))
        
        if not allowed_file(resume_file.filename):
            logger.error(f"Invalid file type: {resume_file.filename}")
            flash('Invalid file type. Please upload PDF or DOCX files only.', 'error')
            return redirect(url_for('index'))
        
        # Save uploaded file
        filename = secure_filename(resume_file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        logger.info(f"Saving file to: {file_path}")
        
        try:
            resume_file.save(file_path)
            file_size = os.path.getsize(file_path)
            logger.info(f"File saved successfully. Size: {file_size} bytes")
        except Exception as e:
            logger.error(f"Error saving file: {e}")
            flash(f'Error saving file: {str(e)}', 'error')
            return redirect(url_for('index'))
        
        try:
            # Perform analysis
            logger.info("Starting resume analysis...")
            results = analyze_resume(file_path, job_description)
            logger.info(f"Analysis complete. Results: {results}")
            
            # Clean up uploaded file
            os.remove(file_path)
            logger.info("File cleaned up successfully")
            
            # Render results page
            logger.info("Rendering results page")
            return render_template('results.html', 
                                 results=results, 
                                 filename=filename)
        
        except Exception as e:
            # Clean up uploaded file on error
            if os.path.exists(file_path):
                os.remove(file_path)
                logger.info("File cleaned up after error")
            
            logger.error(f"Analysis error: {str(e)}")
            logger.error(f"Traceback: {traceback.format_exc()}")
            flash(f'Error analyzing resume: {str(e)}', 'error')
            return redirect(url_for('index'))
    
    except Exception as e:
        logger.error(f"Request handling error: {str(e)}")
        logger.error(f"Traceback: {traceback.format_exc()}")
        flash(f'Request error: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/test')
def test():
    """Simple test endpoint."""
    return jsonify({
        'status': 'ok',
        'message': 'Web interface is working',
        'upload_folder': UPLOAD_FOLDER,
        'upload_folder_exists': os.path.exists(UPLOAD_FOLDER)
    })

@app.route('/test-upload')
def test_upload():
    """Test upload page."""
    return render_template('test.html')

@app.errorhandler(413)
def too_large(e):
    """Handle file too large error."""
    logger.error("File too large error")
    flash('File is too large. Maximum size is 16MB.', 'error')
    return redirect(url_for('index'))

@app.errorhandler(500)
def internal_error(e):
    """Handle internal server errors."""
    logger.error(f"Internal server error: {e}")
    flash('Internal server error. Please try again.', 'error')
    return redirect(url_for('index'))

if __name__ == '__main__':
    print("=" * 60)
    print("🐛 AI RESUME ANALYZER - DEBUG WEB INTERFACE")
    print("=" * 60)
    print()
    print("Starting debug web server...")
    print("📱 Open your browser and go to: http://localhost:5000")
    print("🧪 Test endpoint: http://localhost:5000/test")
    print("🔄 Press Ctrl+C to stop the server")
    print()
    print("Debug features enabled:")
    print("  • Detailed request logging")
    print("  • File upload debugging")
    print("  • Error stack traces")
    print("  • Analysis step tracking")
    print()
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)