"""
Custom Exception Classes for AI Resume Analyzer

Defines a hierarchy of custom exceptions for different error scenarios
in the resume analysis system.
"""


class ResumeAnalysisError(Exception):
    """Base exception for resume analysis errors."""
    pass


class FileProcessingError(ResumeAnalysisError):
    """Errors related to file processing and text extraction."""
    pass


class TextAnalysisError(ResumeAnalysisError):
    """Errors related to text analysis and NLP processing."""
    pass


class ValidationError(ResumeAnalysisError):
    """Errors related to input validation."""
    pass


class SystemError(ResumeAnalysisError):
    """Errors related to system-level issues."""
    pass