email = input("Enter email: ").strip()

if email.count("@") != 1:
    raise SystemExit("Please enter an email in the format name@example.com.")

username, domain = email.split("@")
if not username or "." not in domain:
    raise SystemExit("Please enter a valid-looking email address.")

print("Username:", username)
print("Domain:", domain)
