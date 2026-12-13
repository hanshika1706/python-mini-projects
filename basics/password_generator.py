import secrets
import string

length = int(input("Password length (minimum 8): "))
if length < 8:
    raise SystemExit("Choose a length of at least 8.")

characters = string.ascii_letters + string.digits + "!@#$%"
password = "".join(secrets.choice(characters) for _ in range(length))
print(password)
