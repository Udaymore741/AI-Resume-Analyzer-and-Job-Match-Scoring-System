"""
Create a valid but empty PDF file for testing.
"""

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

def create_empty_pdf():
    """Create a valid PDF file with no content."""
    c = canvas.Canvas("empty_content_resume.pdf", pagesize=letter)
    # Create a page with no content
    c.showPage()
    c.save()
    print("Empty content PDF created: empty_content_resume.pdf")

if __name__ == "__main__":
    create_empty_pdf()