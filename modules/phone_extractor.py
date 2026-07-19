import re

def extract_phone(text):
    """
    Extracts Indian phone numbers.
    Supports:
    9876543210
    98765 43210
    +91 9876543210
    +91 98765 43210
    +91-98765-43210
    """

    pattern = r"(?:\+91[\s-]*)?([6-9]\d{4}[\s-]?\d{5})"

    match = re.search(pattern, text)

    if match:
        phone = match.group(1)
        phone = re.sub(r"[\s-]", "", phone)  # Remove spaces and hyphens
        return phone

    return "Not Found"