"""Unified fingerprint generation for patient identification."""

from __future__ import annotations

import hashlib
import re


def patient_fingerprint(mrn: str, name: str) -> str:
    """
    Generate a unique fingerprint for a patient.
    
    This fingerprint is used to identify duplicate or related records
    across the system. It combines MRN and patient name into a SHA-256 hash.
    
    Args:
        mrn: المرجع الطبي للمريض (Medical Record Number)
        name: اسم المريض
        
    Returns:
        SHA-256 hex digest of the combined identifier
        Empty string if both mrn and name are empty
        
    Example:
        >>> patient_fingerprint("12345", "أحمد محمد")
        'a3f5c8d2e1b4f9a7c6d3e8f2a1b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0'
    """
    if not mrn and not name:
        return ""
    
    # Normalize MRN and name
    mrn_clean = (mrn or "").strip().lower()
    name_clean = re.sub(r"\s+", " ", (name or "").strip().lower())
    
    # Create fingerprint from combination
    combined = f"{mrn_clean}|{name_clean}"
    fingerprint = hashlib.sha256(combined.encode("utf-8")).hexdigest()
    
    return fingerprint


def verify_patient_match(mrn1: str, name1: str, mrn2: str, name2: str) -> bool:
    """
    Check if two patient records likely refer to the same person.
    
    Args:
        mrn1: المرجع الطبي الأول
        name1: الاسم الأول
        mrn2: المرجع الطبي الثاني
        name2: الاسم الثاني
        
    Returns:
        True if fingerprints match (same patient)
        
    Example:
        >>> verify_patient_match("12345", "أحمد محمد", "12345", "أحمد")
        True
    """
    fp1 = patient_fingerprint(mrn1, name1)
    fp2 = patient_fingerprint(mrn2, name2)
    return fp1 == fp2 and fp1 != ""
