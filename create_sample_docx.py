"""
Utility script to create a sample DOCX resume for testing.
"""

from docx import Document

def create_sample_docx():
    """Create a sample DOCX resume from text content."""
    # Read the sample resume content
    with open('sample_resume_content.txt', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Create a new document
    doc = Document()
    
    # Split content into lines and add to document
    lines = content.split('\n')
    
    for line in lines:
        if line.strip():  # Skip empty lines
            doc.add_paragraph(line)
    
    # Save the document
    doc.save('sample_resume.docx')
    print("Sample DOCX resume created successfully: sample_resume.docx")

if __name__ == "__main__":
    create_sample_docx()