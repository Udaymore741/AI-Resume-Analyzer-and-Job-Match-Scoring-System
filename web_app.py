"""
Web Interface for AI Resume Analyzer and Job Match Scoring System

Flask-based web application that provides a simple interface for uploading
resumes and job descriptions, then displays analysis results.
"""

from flask import Flask, render_template, request, jsonify, flash, redirect, url_for
import os
import tempfile
from werkzeug.utils import secure_filename
from app import analyze_resume
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this-in-production'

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
    return render_template('index.html')


@app.route('/analyze', methods=['POST'])
def analyze():
    """Handle file upload and analysis."""
    try:
        print("=== ANALYZE REQUEST RECEIVED ===")
        print(f"Files in request: {list(request.files.keys())}")
        print(f"Form data: {list(request.form.keys())}")
        
        # Check if files were uploaded
        if 'resume' not in request.files:
            print("ERROR: No resume file in request")
            flash('No resume file uploaded', 'error')
            return redirect(url_for('index'))
        
        resume_file = request.files['resume']
        job_description = request.form.get('job_description', '').strip()
        
        print(f"Resume filename: {resume_file.filename}")
        print(f"Job description length: {len(job_description)}")
        
        # Validate inputs
        if resume_file.filename == '':
            print("ERROR: Empty filename")
            flash('No resume file selected', 'error')
            return redirect(url_for('index'))
        
        if not job_description:
            print("ERROR: Empty job description")
            flash('Job description is required', 'error')
            return redirect(url_for('index'))
        
        if not allowed_file(resume_file.filename):
            print(f"ERROR: Invalid file type: {resume_file.filename}")
            flash('Invalid file type. Please upload PDF or DOCX files only.', 'error')
            return redirect(url_for('index'))
        
        # Save uploaded file
        filename = secure_filename(resume_file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        print(f"Saving file to: {file_path}")
        resume_file.save(file_path)
        
        try:
            # Perform analysis
            logger.info(f"Analyzing resume: {filename}")
            print("Starting analysis...")
            results = analyze_resume(file_path, job_description)
            print(f"Analysis complete. Match score: {results.get('match_score', 'N/A')}")
            
            # Clean up uploaded file
            os.remove(file_path)
            print("File cleaned up successfully")
            
            # Render results page
            return render_template('results.html', 
                                 results=results, 
                                 filename=filename)
        
        except Exception as e:
            # Clean up uploaded file on error
            if os.path.exists(file_path):
                os.remove(file_path)
            
            logger.error(f"Analysis error: {str(e)}")
            print(f"ANALYSIS ERROR: {str(e)}")
            import traceback
            traceback.print_exc()
            flash(f'Error analyzing resume: {str(e)}', 'error')
            return redirect(url_for('index'))
    
    except Exception as e:
        logger.error(f"Upload error: {str(e)}")
        print(f"UPLOAD ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        flash(f'Upload error: {str(e)}', 'error')
        return redirect(url_for('index'))


@app.route('/api/analyze', methods=['POST'])
def api_analyze():
    """API endpoint for programmatic access."""
    try:
        # Check if files were uploaded
        if 'resume' not in request.files:
            return jsonify({'error': 'No resume file uploaded'}), 400
        
        resume_file = request.files['resume']
        job_description = request.form.get('job_description', '').strip()
        
        # Validate inputs
        if resume_file.filename == '':
            return jsonify({'error': 'No resume file selected'}), 400
        
        if not job_description:
            return jsonify({'error': 'Job description is required'}), 400
        
        if not allowed_file(resume_file.filename):
            return jsonify({'error': 'Invalid file type. Please upload PDF or DOCX files only.'}), 400
        
        # Save uploaded file temporarily
        filename = secure_filename(resume_file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        resume_file.save(file_path)
        
        try:
            # Perform analysis
            results = analyze_resume(file_path, job_description)
            
            # Clean up uploaded file
            os.remove(file_path)
            
            return jsonify({
                'success': True,
                'results': results,
                'filename': filename
            })
        
        except Exception as e:
            # Clean up uploaded file on error
            if os.path.exists(file_path):
                os.remove(file_path)
            
            return jsonify({'error': f'Analysis error: {str(e)}'}), 500
    
    except Exception as e:
        return jsonify({'error': f'Upload error: {str(e)}'}), 500


@app.errorhandler(413)
def too_large(e):
    """Handle file too large error."""
    flash('File is too large. Maximum size is 16MB.', 'error')
    return redirect(url_for('index'))


if __name__ == '__main__':
    print("Starting AI Resume Analyzer Web Interface...")
    print("Open your browser and go to: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)