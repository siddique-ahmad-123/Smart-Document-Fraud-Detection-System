"""
Fraud Detection Core Logic Module
Contains keyword detection, pattern validation, and scoring system.
"""

import re
from datetime import datetime


# Suspicious keywords with associated weights
SUSPICIOUS_KEYWORDS = {
    "fake": 30, "edited": 30, "tampered": 30, "duplicate": 30,
    "mismatch": 30, "forged": 30, "counterfeit": 30, "fabricated": 30,
    "falsified": 25, "altered": 25, "manipulated": 25, "fraudulent": 30,
    "unauthorized": 20, "suspicious": 15, "irregular": 15,
    "photoshopped": 30, "cloned": 25, "replica": 20
}

# Invalid date patterns
INVALID_DATE_PATTERNS = [
    r'\b(\d{2})/(\d{2})/(\d{4})\b',  # MM/DD/YYYY
    r'\b(\d{4})-(\d{2})-(\d{2})\b',  # YYYY-MM-DD
    r'\b(\d{2})-(\d{2})-(\d{4})\b',  # DD-MM-YYYY
]

# Unrealistic number thresholds
UNREALISTIC_THRESHOLDS = {
    "salary": 10_000_000,
    "amount": 100_000_000,
    "age": 150,
    "year": 2100,
}


def detect_keywords(text: str) -> tuple[int, list[str]]:
    """Detect suspicious keywords in text."""
    score = 0
    reasons = []
    found_keywords = []
    text_lower = text.lower()

    for keyword, weight in SUSPICIOUS_KEYWORDS.items():
        if keyword in text_lower:
            found_keywords.append(keyword)
            score += weight

    if found_keywords:
        reasons.append(f"Suspicious keywords detected: {', '.join(found_keywords)}")

    # Cap keyword score at 30 (single category max)
    return min(score, 30), reasons


def validate_dates(text: str) -> tuple[int, list[str]]:
    """Check for invalid date formats and values."""
    score = 0
    reasons = []

    for pattern in INVALID_DATE_PATTERNS:
        matches = re.findall(pattern, text)
        for match in matches:
            try:
                if len(match[0]) == 4:  # YYYY-MM-DD
                    year, month, day = int(match[0]), int(match[1]), int(match[2])
                elif len(match[2]) == 4:
                    if int(match[0]) > 12:  # DD-MM-YYYY
                        day, month, year = int(match[0]), int(match[1]), int(match[2])
                    else:  # MM/DD/YYYY
                        month, day, year = int(match[0]), int(match[1]), int(match[2])
                else:
                    continue

                # Check for invalid dates
                if month < 1 or month > 12 or day < 1 or day > 31:
                    score += 20
                    reasons.append(f"Invalid date found: {'/'.join(match)}")
                elif year < 1900 or year > datetime.now().year + 5:
                    score += 20
                    reasons.append(f"Unrealistic date year: {'/'.join(match)}")

                # Future dates in financial documents
                try:
                    date_obj = datetime(year, month, day)
                    if date_obj > datetime.now():
                        score += 10
                        reasons.append(f"Future date detected: {'/'.join(match)}")
                except ValueError:
                    score += 20
                    reasons.append(f"Invalid date value: {'/'.join(match)}")

            except (ValueError, IndexError):
                continue

    return min(score, 20), reasons


def validate_patterns(text: str) -> tuple[int, list[str]]:
    """Check for unrealistic numbers and suspicious patterns."""
    score = 0
    reasons = []
    text_lower = text.lower()

    # Check for unrealistic salary/amount values
    salary_patterns = re.findall(
        r'(?:salary|income|amount|total|sum|payment)[:\s]*[\$₹€£]?\s*(\d[\d,]*\.?\d*)',
        text_lower
    )
    for match in salary_patterns:
        try:
            value = float(match.replace(',', ''))
            if value > UNREALISTIC_THRESHOLDS["salary"]:
                score += 20
                reasons.append(f"Unrealistic monetary value detected: {match}")
        except ValueError:
            continue

    # Check for unrealistic age
    age_patterns = re.findall(r'(?:age)[:\s]*(\d+)', text_lower)
    for match in age_patterns:
        try:
            age = int(match)
            if age > UNREALISTIC_THRESHOLDS["age"] or age < 0:
                score += 20
                reasons.append(f"Unrealistic age value: {match}")
        except ValueError:
            continue

    # Check for repeated characters (potential data tampering)
    repeated = re.findall(r'(.)\1{9,}', text)
    if repeated:
        score += 10
        reasons.append("Suspicious repeated character patterns detected")

    # Check for mixed scripts (potential copy-paste fraud)
    has_latin = bool(re.search(r'[a-zA-Z]', text))
    has_cyrillic = bool(re.search(r'[\u0400-\u04FF]', text))
    if has_latin and has_cyrillic:
        score += 15
        reasons.append("Mixed character scripts detected (possible homoglyph attack)")

    return min(score, 20), reasons


def check_ocr_consistency(text: str, is_ocr: bool = False) -> tuple[int, list[str]]:
    """Check for OCR-related inconsistencies."""
    score = 0
    reasons = []

    if not is_ocr:
        return score, reasons

    # Check for common OCR artifacts
    ocr_artifacts = [r'[|]{2,}', r'[_]{5,}', r'[\^~`]{3,}']
    for pattern in ocr_artifacts:
        if re.search(pattern, text):
            score += 15
            reasons.append("OCR artifacts detected — possible image manipulation")
            break

    # Very short extracted text from a document (suspicious)
    if len(text.strip()) < 10:
        score += 20
        reasons.append("Very little text extracted from document — possible blank/redacted document")

    # Check for unusual whitespace patterns
    lines = text.split('\n')
    empty_line_ratio = sum(1 for l in lines if not l.strip()) / max(len(lines), 1)
    if empty_line_ratio > 0.7:
        score += 10
        reasons.append("Excessive empty lines in OCR output — possible content removal")

    return min(score, 30), reasons


def analyze_text(text: str, is_ocr: bool = False) -> dict:
    """
    Main fraud analysis function.
    Combines all detection methods and returns a comprehensive result.
    """
    if not text or not text.strip():
        return {
            "fraud": False,
            "score": 0,
            "risk": "Low",
            "reasons": ["No text provided for analysis"],
            "details": {
                "keyword_score": 0,
                "pattern_score": 0,
                "date_score": 0,
                "ocr_score": 0
            }
        }

    keyword_score, keyword_reasons = detect_keywords(text)
    date_score, date_reasons = validate_dates(text)
    pattern_score, pattern_reasons = validate_patterns(text)
    ocr_score, ocr_reasons = check_ocr_consistency(text, is_ocr)

    total_score = min(keyword_score + date_score + pattern_score + ocr_score, 100)

    all_reasons = keyword_reasons + date_reasons + pattern_reasons + ocr_reasons

    if total_score >= 60:
        risk = "High"
    elif total_score >= 30:
        risk = "Medium"
    else:
        risk = "Low"

    return {
        "fraud": total_score >= 30,
        "score": total_score,
        "risk": risk,
        "reasons": all_reasons if all_reasons else ["No suspicious indicators found"],
        "details": {
            "keyword_score": keyword_score,
            "pattern_score": pattern_score,
            "date_score": date_score,
            "ocr_score": ocr_score
        }
    }
