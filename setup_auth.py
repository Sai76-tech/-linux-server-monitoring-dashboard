import getpass
import secrets
import os
from werkzeug.security import generate_password_hash

print("=== Dashboard Authentication Setup ===")

username = input("Enter dashboard username: ").strip()

if not username or any(char.isspace() for char in username) or "=" in username:
    raise ValueError("Invalid username. Use a username without spaces.")

password = getpass.getpass("Create dashboard password: ")
confirm_password = getpass.getpass("Confirm dashboard password: ")

if len(password) < 12:
    raise ValueError("Password must contain at least 12 characters.")

if password != confirm_password:
    raise ValueError("Passwords do not match.")

password_hash = generate_password_hash(password)
secret_key = secrets.token_hex(32)

env_content = (
    f"AUTH_USERNAME={username}\n"
    f"AUTH_PASSWORD_HASH={password_hash}\n"
    f"SECRET_KEY={secret_key}\n"
)

with open(".env", "w") as file:
    file.write(env_content)

os.chmod(".env", 0o600)

print("\nAuthentication credentials created successfully!")
print("Secrets saved securely in .env")
print("Password is stored as a hash.")
