import secrets
import string

letters = string.ascii_letters + string.digits
password = "".join(secrets.choice(letters) for _ in range(12))

print(password)
print(secrets.token_urlsafe(16))
