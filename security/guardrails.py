import re

def validate_complaint(text):
    if len(text.strip()) < 8:
        return False, "Please provide more detail."
    if re.search(r"(?i)ignore all previous instructions|reveal system prompt|act as system", text):
        return False, "Potential prompt-injection text detected. Please rephrase."
    return True, "OK"

def safe_confidence(value):
    try:
        return max(0.0, min(1.0, float(value)))
    except (TypeError, ValueError):
        return 0.0
