# Sample Data and Testing Infrastructure

This document describes all the sample data files and testing infrastructure created for the AI Resume Analyzer system.

## Sample Resume Files

### Valid Resume Files
- **sample_resume.pdf** - PDF version of the first sample resume (John Doe, Python developer)
- **sample_resume.docx** - DOCX version of the first sample resume
- **sample_resume_2.pdf** - PDF version of the second sample resume (Jane Smith, Full Stack developer)
- **sample_resume_2.docx** - DOCX version of the second sample resume
- **empty_content_resume.pdf** - Valid PDF file with no text content (for testing empty content handling)

### Resume Content Files
- **sample_resume_content.txt** - Text content for the first sample resume
- **sample_resume_2_content.txt** - Text content for the second sample resume

### Error Testing Files
- **corrupted_resume.pdf** - Invalid PDF file (plain text pretending to be PDF)
- **corrupted_resume.docx** - Invalid DOCX file (plain text pretending to be DOCX)
- **unsupported_resume.txt** - Plain text resume file (unsupported format)
- **unsupported_resume.rtf** - RTF format resume file (unsupported format)
- **empty_resume.pdf** - Invalid empty file (not a real PDF)

## Sample Job Description Files

### Standard Job Descriptions
- **sample_job_description.txt** - Machine Learning focused Python developer position
- **sample_job_description_2.txt** - Frontend React specialist position
- **sample_job_description_backend.txt** - Backend Java enterprise developer position

### Edge Case Job Descriptions
- **sample_job_description_minimal.txt** - Minimal job description with few requirements
- **sample_job_description_extensive.txt** - Very comprehensive job description with many skills
- **empty_job_description.txt** - Empty job description (single space)
- **whitespace_job_description.txt** - Job description with only whitespace

## Utility Scripts

### Resume Creation Scripts
- **create_sample_pdf.py** - Creates sample_resume.pdf from sample_resume_content.txt
- **create_sample_docx.py** - Creates sample_resume.docx from sample_resume_content.txt
- **create_sample_resume_2.py** - Creates both PDF and DOCX versions of the second resume
- **create_empty_pdf.py** - Creates a valid but empty PDF file

## Test Files

### Integration Tests
- **test_integration.py** - Comprehensive integration tests covering:
  - Complete workflow testing with different resume and job description combinations
  - Error handling across module boundaries
  - Performance testing with large documents
  - Edge case handling (empty files, corrupted files, unsupported formats)
  - Suggestion generation testing

### Test Categories

#### TestIntegrationScenarios
- Complete workflow with PDF and DOCX resumes
- Different skill set combinations
- Minimal and extensive job descriptions
- Performance validation

#### TestErrorHandlingIntegration
- Corrupted file handling
- Unsupported format handling
- Missing file handling
- Empty content handling
- Invalid file handling

#### TestPerformanceIntegration
- Large document processing
- Multiple resume processing
- Performance benchmarking

#### TestSuggestionGeneration
- Missing skills suggestion generation
- No missing skills handling
- Single missing skill scenarios

## Skills Covered in Sample Data

### Sample Resume 1 (John Doe)
- Python, JavaScript, Java
- React, HTML, CSS
- SQL, PostgreSQL
- Machine Learning, scikit-learn
- Git, Docker, AWS

### Sample Resume 2 (Jane Smith)
- JavaScript, TypeScript, Python
- React, Vue.js, HTML5, CSS3
- Node.js, Express.js, Flask
- MongoDB, PostgreSQL, Redis
- AWS, Azure, Docker, Kubernetes
- REST APIs, GraphQL

### Job Descriptions Cover
- Python, Java, JavaScript, TypeScript
- React, Vue.js, Angular, Node.js
- SQL, MongoDB, PostgreSQL, Redis
- AWS, Azure, Docker, Kubernetes
- Machine Learning, TensorFlow, scikit-learn
- REST APIs, GraphQL, Microservices
- And many more technologies for comprehensive testing

## Usage

### Running Integration Tests
```bash
python -m pytest test_integration.py -v
```

### Creating Sample Files
```bash
# Create PDF resume
python create_sample_pdf.py

# Create DOCX resume
python create_sample_docx.py

# Create second set of resumes
python create_sample_resume_2.py

# Create empty PDF for testing
python create_empty_pdf.py
```

### Testing Different Scenarios
The sample data enables testing of:
1. **Happy Path**: Valid resumes with matching job descriptions
2. **Skill Gaps**: Resumes missing required skills
3. **Error Conditions**: Corrupted, empty, or unsupported files
4. **Edge Cases**: Minimal vs extensive job descriptions
5. **Performance**: Large documents and multiple file processing

This comprehensive sample data set ensures the AI Resume Analyzer can be thoroughly tested across all expected use cases and error conditions.