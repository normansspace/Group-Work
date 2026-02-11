def validate_email(email):
    if email.count("@") != 1:
        return False
    if "." not in email:
        return False
    if " " in email:
        return False
    return True

