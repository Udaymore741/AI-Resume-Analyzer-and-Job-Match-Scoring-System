"""
Resume Parser Module

Handles extraction of text content from resume files in multiple formats.
Supports PDF and DOCX files with comprehensive error handling.
"""

import pdfplumber
from docx import Document
import os
import logging
from typing import Optional
from exceptions import FileProcessingError

# Configure logging
logger = logging.getLogger(__name__)


class ResumeParser:
    """
    Parser for extracting text content from resume files.
    
    Supports PDF and DOCX formats with automatic format detection
    and comprehensive error handling.
    """
    
    def extract_text_from_pdf(self, file_path: str) -> str:
        """
        Extract text content from a PDF file.
        
        Args:
            file_path: Path to the PDF file
            
        Returns:
            Extracted text content as string
            
        Raises:
            FileProcessingError: If file cannot be processed
        """
        try:
            logger.info(f"Extracting text from PDF: {file_path}")
            
            if not os.path.exists(file_path):
                raise FileProcessingError(f"File not found: {file_path}")
            
            text = ""
            with pdfplumber.open(file_path) as pdf:
                logger.debug(f"PDF has {len(pdf.pages)} pages")
                for page_num, page in enumerate(pdf.pages, 1):
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
                        logger.debug(f"Extracted {len(page_text)} characters from page {page_num}")
            
            extracted_text = text.strip()
            logger.info(f"Successfully extracted {len(extracted_text)} characters from PDF")
            return extracted_text
            
        except Exception as e:
            if isinstance(e, FileProcessingError):
                logger.error(f"File processing error: {str(e)}")
                raise
            logger.error(f"Unexpected error processing PDF {file_path}: {str(e)}")
            raise FileProcessingError(f"Error processing PDF file: {str(e)}")
    
    def extract_text_from_docx(self, file_path: str) -> str:
        """
        Extract text content from a DOCX file.
        
        Args:
            file_path: Path to the DOCX file
            
        Returns:
            Extracted text content as string
            
        Raises:
            FileProcessingError: If file cannot be processed
        """
        try:
            logger.info(f"Extracting text from DOCX: {file_path}")
            
            if not os.path.exists(file_path):
                raise FileProcessingError(f"File not found: {file_path}")
            
            doc = Document(file_path)
            text = ""
            
            paragraph_count = 0
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
                paragraph_count += 1
            
            extracted_text = text.strip()
            logger.info(f"Successfully extracted {len(extracted_text)} characters from {paragraph_count} paragraphs")
            return extracted_text
            
        except Exception as e:
            if isinstance(e, FileProcessingError):
                logger.error(f"File processing error: {str(e)}")
                raise
            logger.error(f"Unexpected error processing DOCX {file_path}: {str(e)}")
            raise FileProcessingError(f"Error processing DOCX file: {str(e)}")
    
    def parse_resume(self, file_path: str) -> str:
        """
        Parse resume file with automatic format detection.
        
        Args:
            file_path: Path to the resume file
            
        Returns:
            Extracted text content as string
            
        Raises:
            FileProcessingError: If file format is unsupported or processing fails
        """
        logger.info(f"Parsing resume file: {file_path}")
        
        if not os.path.exists(file_path):
            raise FileProcessingError(f"File not found: {file_path}")
        
        # Get file extension
        _, ext = os.path.splitext(file_path.lower())
        logger.debug(f"Detected file extension: {ext}")
        
        if ext == '.pdf':
            return self.extract_text_from_pdf(file_path)
        elif ext in ['.docx', '.doc']:
            return self.extract_text_from_docx(file_path)
        else:
            error_msg = (f"Unsupported file format: {ext}. "
                        "Supported formats: PDF (.pdf), DOCX (.docx)")
            logger.error(error_msg)
            raise FileProcessingError(error_msg)