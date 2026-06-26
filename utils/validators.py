"""Data validation utilities."""

from __future__ import annotations

import re
from datetime import datetime
from typing import Optional


class ValidationError(ValueError):
    """Custom validation error."""
    pass


class Validators:
    """Collection of validation functions."""

    @staticmethod
    def validate_mrn(mrn: str, min_len: int = 3, max_len: int = 12) -> bool:
        """
        Validate Medical Record Number.
        
        Args:
            mrn: المرجع الطبي للمريض
            min_len: الحد الأدنى للطول
            max_len: الحد الأقصى للطول
            
        Returns:
            True if valid MRN
            
        Raises:
            ValidationError: If MRN is invalid
        """
        mrn = (mrn or "").strip()
        if not mrn:
            raise ValidationError("MRN cannot be empty")
        if not re.match(r'^\d+$', mrn):
            raise ValidationError("MRN must contain only digits")
        if not (min_len <= len(mrn) <= max_len):
            raise ValidationError(f"MRN length must be between {min_len} and {max_len}")
        return True

    @staticmethod
    def validate_date(date_str: str, format: str = "%Y-%m-%d") -> bool:
        """
        Validate date format.
        
        Args:
            date_str: تاريخ بصيغة نصية
            format: صيغة التاريخ المتوقعة
            
        Returns:
            True if valid date
            
        Raises:
            ValidationError: If date is invalid
        """
        date_str = (date_str or "").strip()
        if not date_str:
            raise ValidationError("Date cannot be empty")
        try:
            datetime.strptime(date_str, format)
            return True
        except ValueError as e:
            raise ValidationError(f"Invalid date format: {e}")

    @staticmethod
    def validate_patient_name(name: str, min_len: int = 2, max_len: int = 100) -> bool:
        """
        Validate patient name.
        
        Args:
            name: اسم المريض
            min_len: الحد الأدنى للطول
            max_len: الحد الأقصى للطول
            
        Returns:
            True if valid name
            
        Raises:
            ValidationError: If name is invalid
        """
        name = (name or "").strip()
        if not name:
            raise ValidationError("Name cannot be empty")
        if not (min_len <= len(name) <= max_len):
            raise ValidationError(f"Name length must be between {min_len} and {max_len}")
        if re.search(r'[<>:"|\\/?*]', name):
            raise ValidationError("Name contains invalid characters")
        return True

    @staticmethod
    def validate_confidence(confidence: float) -> bool:
        """
        Validate confidence score.
        
        Args:
            confidence: درجة الثقة
            
        Returns:
            True if valid confidence
            
        Raises:
            ValidationError: If confidence is invalid
        """
        if not isinstance(confidence, (int, float)):
            raise ValidationError("Confidence must be a number")
        if not (0 <= confidence <= 100):
            raise ValidationError("Confidence must be between 0 and 100")
        return True

    @staticmethod
    def sanitize_filename(filename: str, max_len: int = 60) -> str:
        """
        Sanitize filename for filesystem compatibility.
        
        Args:
            filename: اسم الملف
            max_len: الحد الأقصى للطول
            
        Returns:
            Sanitized filename
        """
        # Remove invalid characters
        filename = re.sub(r'[<>:"|?*\\\/]', '_', filename)
        # Replace multiple spaces
        filename = re.sub(r'\s+', '_', filename).strip('_. ')
        # Limit length
        filename = filename[:max_len]
        return filename or "document"

    @staticmethod
    def validate_drugs(drugs: list[str] | str) -> list[str]:
        """
        Validate and normalize drug list.
        
        Args:
            drugs: قائمة الأدوية أو نص
            
        Returns:
            Normalized drug list
            
        Raises:
            ValidationError: If drugs data is invalid
        """
        if isinstance(drugs, str):
            if not drugs.strip():
                return []
            drugs = [d.strip() for d in drugs.split(',')]
        
        if not isinstance(drugs, list):
            raise ValidationError("Drugs must be a list or comma-separated string")
        
        # Clean and validate each drug
        validated = []
        for drug in drugs:
            if isinstance(drug, str):
                clean = drug.strip()
                if clean and len(clean) <= 100:
                    validated.append(clean)
        
        return validated
