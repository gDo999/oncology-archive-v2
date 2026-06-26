"""Custom exceptions for the application."""

from __future__ import annotations


class OCRException(Exception):
    """Exception raised for OCR-related errors."""
    pass


class DocumentProcessingException(Exception):
    """Exception raised for document processing errors."""
    pass


class DataExtractionException(Exception):
    """Exception raised for data extraction errors."""
    pass


class FileManagementException(Exception):
    """Exception raised for file management errors."""
    pass


class DatabaseException(Exception):
    """Exception raised for database-related errors."""
    pass


class ConfigurationException(Exception):
    """Exception raised for configuration errors."""
    pass


class ValidationException(Exception):
    """Exception raised for validation errors."""
    pass
