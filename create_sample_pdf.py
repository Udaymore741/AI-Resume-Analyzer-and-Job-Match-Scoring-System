"""
Utility script to create a sample PDF resume for testing.
This script creates a simple PDF from the sample resume content.
"""

try:
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import letter
    
    def create_sample_pdf():
        """Create a sample PDF resume from text content."""
        # Read the sample resume content
        with open('sample_resume_content.txt', 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Create PDF
        c = canvas.Canvas("sample_resume.pdf", pagesize=letter)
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
        print("Sample PDF resume created successfully: sample_resume.pdf")

    if __name__ == "__main__":
        create_sample_pdf()

except ImportError:
    print("reportlab not available. Creating a note about PDF creation.")
    with open('PDF_CREATION_NOTE.txt', 'w') as f:
        f.write("""
PDF Creation Note:
==================

To create the sample_resume.pdf file, you can either:

1. Install reportlab and run the create_sample_pdf.py script:
   pip install reportlab
   python create_sample_pdf.py

2. Manually create a PDF from the content in sample_resume_content.txt

3. Use any PDF creation tool to convert the text content to PDF

The sample_resume_content.txt file contains the resume content that should be in the PDF.
""")
    print("Created PDF_CREATION_NOTE.txt with instructions for creating the sample PDF.")