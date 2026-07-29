import re


def check_password(password):

    score = 0
    report = []


    # Length
    if len(password) >= 8:
        score += 20
        report.append("Password length is good")
    else:
        report.append("Use at least 8 characters")


    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 20
        report.append("Contains uppercase letters")
    else:
        report.append("Add uppercase letters")


    # Lowercase
    if re.search(r"[a-z]", password):
        score += 20
        report.append("Contains lowercase letters")
    else:
        report.append("Add lowercase letters")


    # Numbers
    if re.search(r"[0-9]", password):
        score += 20
        report.append("Contains numbers")
    else:
        report.append("Add numbers")


    # Special characters
    if re.search(r"[!@#$%^&*()_+=\-]", password):
        score += 20
        report.append("Contains special characters")
    else:
        report.append("Add special characters")


    if score >= 80:
        strength = "STRONG"

    elif score >= 50:
        strength = "MEDIUM"

    else:
        strength = "WEAK"


    return {
        "score": score,
        "strength": strength,
        "report": report
    }