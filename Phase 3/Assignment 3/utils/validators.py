from utils.normalizer import normalize_phone

def validate_name(name):

    if not name or not name.strip():
        return False

    return True

def validate_phone(phone):

    if not phone or not phone.strip():
        return False

    normalized_phone = normalize_phone(phone)

    if not normalized_phone.startswith("+923"):
        return False

    if len(normalized_phone) != 13:
        return False

    if not normalized_phone[1:].isdigit():
        return False
    
    return True

def validate_email(email):

    if not email:
        return True

    if "@" not in email:
        return False

    parts = email.split("@")

    if len(parts) != 2:
        return False

    username = parts[0]
    domain = parts[1]

    if not username or not domain:
        return False

    if "." not in domain:
        return False

    if domain.startswith(".") or domain.endswith("."):
        return False

    return True