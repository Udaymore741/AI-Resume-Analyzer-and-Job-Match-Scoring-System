"""
Utility script to create a second sample resume for testing different skill sets.
"""

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from docx import Document

def create_sample_pdf_2():
    """Create a second sample PDF resume from text content."""
    # Read the sample resume content
    with open('sample_resume_2_content.txt', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Create PDF
    c = canvas.Canvas("sample_resume_2.pdf", pagesize=letter)
    width, height = letter
    
    # Split content into lines
    lines = content.split('\n')
    
    # Starting position
    y_position = height - 50
    
    for line in lines:
        if y_position < 50:  # Start new page if needed
            c.showPage()
            y_position = height - 50
        
        c.drawString(50, y_position, line[:80])  # Limit line length
        y_position -= 15
    
    c.save()
    print("Second sample PDF resume created successfully: sample_resume_2.pdf")

def create_sample_docx_2():
    """Create a second sample DOCX resume from text content."""
    # Read the sample resume content
    with open('sample_resume_2_content.txt', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Create a new document
    doc = Document()
    
    # Split content into lines and add to document
    lines = content.split('\n')
    
    for line in lines:
        if line.strip():  # Skip empty lines
            doc.add_paragraph(line)
    
    # Save the document
    doc.save('sample_resume_2.docx')
    print("Second sample DOCX resume created successfully: sample_resume_2.docx")

if __name__ == "__main__":
    create_sample_pdf_2()
    create_sample_docx_2()