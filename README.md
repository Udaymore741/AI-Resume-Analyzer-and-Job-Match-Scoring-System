# AI Resume Analyzer and Job Match Scoring System

A Python-based application that analyzes candidate resumes and compares them with job descriptions to generate match scores using Natural Language Processing techniques.

## 🌟 Features

- **Multi-format Resume Parsing**: Extract text from PDF and DOCX resume files
- **NLP-based Job Matching**: Calculate similarity scores using TF-IDF vectorization and cosine similarity
- **Skill Detection**: Identify technical skills from resume text using pattern matching
- **Gap Analysis**: Find missing skills compared to job requirements
- **Improvement Suggestions**: Generate actionable recommendations for better job match
- **Web Interface**: Beautiful, user-friendly web interface for easy file uploads
- **Command Line**: Traditional CLI interface for batch processing

## 🚀 Quick Start

### Web Interface (Recommended)
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Start the web server:
   ```bash
   python run_web.py
   ```

3. Open your browser and go to: **http://localhost:5000**

4. Upload your resume and paste the job description to get instant results!

### Command Line Interface
```bash
python app.py
```

## 🎯 Supported Skills

The system can detect the following technical skills:
- **Programming Languages**: Python, Java, JavaScript
- **Frameworks**: React, Node.js
- **Databases**: SQL, MongoDB
- **Cloud Services**: AWS
- **DevOps**: Docker
- **APIs**: REST APIs
- **AI/ML**: Machine Learning, scikit-learn

## 📱 Web Interface Features

- **Drag & Drop Upload**: Simply drag your resume into the browser
- **Real-time Analysis**: Get instant match scores and skill analysis
- **Beautiful Results**: Visual match scores with color-coded indicators
- **Mobile Friendly**: Works on desktop, tablet, and mobile devices
- **Quick Examples**: Pre-loaded job description templates
- **Print Results**: Print or save analysis results

## 📊 Example Output

```
============================================================
AI RESUME ANALYZER - ANALYSIS RESULTS
============================================================

📊 JOB MATCH SCORE: 78.5%

✅ DETECTED SKILLS (8):
  • AWS
  • Docker
  • JavaScript
  • Machine Learning
  • Python
  • React
  • REST APIs
  • SQL

❌ MISSING SKILLS (2):
  • MongoDB
  • Node.js

💡 IMPROVEMENT SUGGESTIONS:
  • Consider adding experience with: MongoDB, Node.js
  • Include specific projects demonstrating these skills
  • Update your resume to include relevant keywords
============================================================
```

## Project Structure

```
resume-analyzer-ai/
├── 🌐 WEB INTERFACE
│   ├── web_app.py                    # Flask web application
│   ├── run_web.py                    # Web server startup script
│   ├── templates/                    # HTML templates
│   │   ├── base.html                # Base template with styling
│   │   ├── index.html               # Upload page
│   │   └── results.html             # Results display page
│   └── static/                      # Static assets (CSS, JS, images)
│
├── 🔧 CORE MODULES
│   ├── app.py                       # Main CLI application entry point
│   ├── resume_parser.py             # PDF/DOCX text extraction
│   ├── job_matcher.py              # NLP similarity analysis
│   └── skill_extractor.py          # Skill pattern matching
│
├── 📊 SAMPLE DATA
│   ├── sample_resume.pdf           # Sample resume for testing
│   ├── sample_resume.docx          # Sample resume (DOCX format)
│   ├── sample_job_description.txt  # Sample job description
│   └── SAMPLE_DATA_README.md       # Sample data documentation
│
├── 🧪 TESTING
│   ├── test_*.py                   # Comprehensive test suite
│   └── test_integration.py         # Integration tests
│
└── 📋 CONFIGURATION
    ├── requirements.txt             # Python dependencies
    ├── README.md                   # This file
    └── WEB_INTERFACE_README.md     # Web interface documentation
```

## Dependencies

### Core Dependencies
- **scikit-learn**: Machine learning algorithms for TF-IDF and cosine similarity
- **pdfplumber**: PDF text extraction
- **python-docx**: DOCX text extraction

### Web Interface Dependencies
- **Flask**: Web framework for the user interface
- **Werkzeug**: WSGI utilities for file handling

### Development Dependencies
- **pytest**: Testing framework
- **hypothesis**: Property-based testing

## Requirements

- Python 3.8 or higher
- 512MB RAM minimum
- Cross-platform compatible (Windows, macOS, Linux)

## Error Handling

The system includes comprehensive error handling for:
- Unsupported file formats
- Corrupted or missing files
- Empty input validation
- Processing failures

## API Usage

The web interface provides a REST API endpoint:

```bash
curl -X POST http://localhost:5000/api/analyze \
  -F "resume=@path/to/resume.pdf" \
  -F "job_description=Your job description text here"
```

## Future Enhancements

- Support for additional file formats
- Extended skill pattern library
- Batch processing capabilities
- Advanced NLP models
- Integration with job boards
- Resume optimization suggestions