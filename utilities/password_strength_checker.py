import re

def check_password(password):
    checks = [
        len(password) >= 8,
        bool(re.search(r"[A-Z]", password)),
        bool(re.search(r"[a-z]", password)),
        bool(re.search(r"[0-9]", password)),
        bool(re.search(r"[!@#$%^&*]", password)),
    ]
    return sum(checks)


if __name__ == "__main__":
    value = input("Enter a sample password to assess: ")
    score = check_password(value)
    level = "Weak" if score <= 2 else "Moderate" if score == 3 else "Strong"
    print(f"{level} ({score}/5 checks passed)")
