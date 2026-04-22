import re

VALID_ROLES = {'admin', 'client', 'employee'}

EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

_PASSWORD_RULES = [
    (lambda p: len(p) >= 8, "Password must be at least 8 characters long."),
    (lambda p: re.search(r"[A-Z]", p), "at least one uppercase character."),
    (lambda p: re.search(r"[a-z]", p), "at least one lowercase character."),
    (lambda p: re.search(r"\d", p), "at least one digit."),
    (lambda p: re.search(r"[!@#$%^&*(),.?\":{}|<>]", p), "at least one special character.")
]

def validate_registration(body: dict) -> list[str]:
    """
    Validates the registration data.
    Returns a list of error messages, or an empty list if valid.
    """
    errors = []
    
    if not isinstance(body, dict):
        return ["Invalid input format. Expected JSON object."]
  
#---Names---
    for field in ['first_name', 'last_name', 'username']:
       val = str(body.get(field, '')).strip()
       if not val:
           errors.append(f"'{field}' is required.")
       elif len(val) < 2 or len(val) > 20:
            errors.append(f"'{field}' must be between 2 and 20 characters long.")

#---Username---
    username = str(body.get('username', '')).strip()
    if not username:
        errors.append("Username is required.")
    elif len(username) < 3 or len(username) > 20:
        errors.append("Username must be between 3 and 20 characters long.")

#---Email---
    email = str(body.get('email', '')).strip()
    if not email:
        errors.append("'Email' is required.")
    elif not EMAIL_REGEX.match(email):
        errors.append("'Email' must be a valid email address.")
    elif len(email) > 120:
        errors.append("'Email' is too long.")

#---Password---
    password = body.get('password', '')
    if not password:
        errors.append("'Password' is required.")
    else:
        failed_rules = [msg for check, msg in _PASSWORD_RULES if not check(password)]
        for rule in failed_rules:
            errors.append(f"Password must contain {rule}")

#---Role---
    role = str(body.get('role', 'client')).lower()
    if role not in VALID_ROLES :
        errors.append(f"Role must be one of {', '.join(VALID_ROLES)}.")
    return errors


def validate_login(body: dict) -> list[str]:
    """
    Validates the login data.
    Returns a list of error messages, or an empty list if valid.
    """
    errors = []
    
    if not isinstance(body, dict):
        return ["Requested body must be a JSON object."]

    if not body.get('email') and not body.get('username'):
        errors.append("'email' or 'username' is required for login.")
    if not body.get('password'):
        errors.append("'password' is required ")

    return errors
def sanitize_register(body: dict) -> dict:
    """
    Sanitizing the registration data.
    Returns a dictionary with sanitized values.
    """
    return {
        'first_name': str(body.get('first_name', '')).strip(),
        'last_name': str(body.get('last_name', '')).strip(),
        'username': str(body.get('username', '')).strip(),
        'email': str(body.get('email', '')).strip().lower(),
        'password': body.get('password', ''),
        'role': body.get('role', 'client').lower()
    }