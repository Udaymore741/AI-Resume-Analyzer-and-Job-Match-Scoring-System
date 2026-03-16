# AI Resume Analyzer - Web Interface

A beautiful, user-friendly web interface for the AI Resume Analyzer system. Upload resumes and job descriptions through your browser and get instant analysis results.

## 🌟 Features

- **Drag & Drop Upload**: Simply drag your resume file into the browser
- **Multiple Formats**: Supports PDF, DOCX, and DOC files
- **Real-time Analysis**: Get instant match scores and skill analysis
- **Beautiful UI**: Modern, responsive design with animations
- **Mobile Friendly**: Works on desktop, tablet, and mobile devices
- **Quick Examples**: Pre-loaded job description templates
- **Print Results**: Print or save analysis results
- **API Endpoint**: Programmatic access for developers

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Start the Web Server
```bash
python run_web.py
```

### 3. Open Your Browser
Navigate to: http://localhost:5000

## 📱 How to Use

### Upload Resume
1. **Drag & Drop**: Drag your resume file directly into the upload area
2. **Browse Files**: Click "Choose File" to select from your computer
3. **Supported Formats**: PDF, DOCX, DOC (max 16MB)

### Add Job Description
1. **Paste Text**: Copy and paste the job description into the text area
2. **Use Examples**: Click quick example buttons for sample job descriptions
3. **Include Details**: Add required skills, responsibilities, and qualifications

### Get Results
1. **Click Analyze**: Hit the "Analyze Resume" button
2. **Wait for Processing**: Analysis typically takes 2-5 seconds
3. **View Results**: See match score, detected skills, missing skills, and suggestions

## 🎨 Interface Features

### Main Upload Page
- **Drag & Drop Zone**: Visual feedback for file uploads
- **Job Description Editor**: Large text area with examples
- **Quick Templates**: Python, Frontend, and Full Stack developer examples
- **File Validation**: Automatic format and size checking

### Results Page
- **Match Score Circle**: Visual percentage with color coding
- **Skills Analysis**: Side-by-side comparison of detected vs missing skills
- **Improvement Suggestions**: Numbered, actionable recommendations
- **Print Support**: Clean printing layout
- **New Analysis**: Easy navigation back to upload page

### Visual Indicators
- **Green (80%+)**: Excellent match
- **Blue (60-79%)**: Good match  
- **Orange (40-59%)**: Moderate match
- **Red (<40%)**: Low match

## 🔧 API Usage

The web interface also provides a REST API endpoint for programmatic access:

### POST /api/analyze
Upload resume and job description programmatically.

**Request:**
```bash
curl -X POST http://localhost:5000/api/analyze \
  -F "resume=@path/to/resume.pdf" \
  -F "job_description=Your job description text here"
```

**Response:**
```json
{
  "success": true,
  "results": {
    "match_score": 75.5,
    "resume_skills": ["Python", "JavaScript", "SQL"],
    "missing_skills": ["React", "AWS"],
    "suggestions": ["Consider adding React experience", "Learn AWS basics"]
  },
  "filename": "resume.pdf"
}
```

## 📁 File Structure

```
├── web_app.py              # Main Flask application
├── run_web.py              # Startup script
├── templates/              # HTML templates
│   ├── base.html          # Base template with styling
│   ├── index.html         # Upload page
│   └── results.html       # Results display page
├── static/                # Static assets (CSS, JS, images)
├── uploads/               # Temporary file storage (auto-created)
└── requirements.txt       # Python dependencies
```

## 🛠️ Configuration

### Environment Variables
- `FLASK_ENV`: Set to 'development' for debug mode
- `SECRET_KEY`: Change the secret key in production
- `MAX_CONTENT_LENGTH`: Adjust maximum file size (default: 16MB)

### Production Deployment
For production deployment, consider:
1. Use a proper WSGI server (Gunicorn, uWSGI)
2. Set up reverse proxy (Nginx, Apache)
3. Configure SSL/HTTPS
4. Set proper secret key
5. Enable logging
6. Set up file cleanup for uploads

### Example Production Command
```bash
gunicorn -w 4 -b 0.0.0.0:5000 web_app:app
```

## 🎯 Browser Support

- **Chrome**: 80+
- **Firefox**: 75+
- **Safari**: 13+
- **Edge**: 80+
- **Mobile**: iOS Safari 13+, Chrome Mobile 80+

## 🔒 Security Features

- **File Type Validation**: Only allows PDF, DOCX, DOC files
- **File Size Limits**: Maximum 16MB upload size
- **Secure Filenames**: Uses werkzeug secure_filename()
- **Temporary Storage**: Uploaded files are deleted after processing
- **Input Validation**: Server-side validation of all inputs
- **Error Handling**: Graceful error handling without exposing internals

## 🐛 Troubleshooting

### Common Issues

**"No module named 'flask'"**
```bash
pip install flask
```

**"Permission denied" on uploads**
- Check that the uploads/ directory is writable
- Run: `chmod 755 uploads/`

**"File too large" error**
- Check file size (max 16MB)
- Compress PDF or convert to DOCX

**Analysis takes too long**
- Large files may take longer to process
- Check server resources and logs

### Debug Mode
To enable debug mode for development:
```python
app.run(debug=True)
```

## 📊 Performance

- **File Processing**: ~1-3 seconds for typical resumes
- **Analysis**: ~2-5 seconds for complete analysis
- **Memory Usage**: ~50-100MB per analysis
- **Concurrent Users**: Supports multiple simultaneous analyses

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is part of the AI Resume Analyzer system. See the main README for license information.

---

**Happy Analyzing! 🎉**

For questions or support, please refer to the main project documentation.