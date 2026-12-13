import getpass
import hashlib
import json
import os
import secrets
import sys
from pathlib import Path


PASSWORD_ITERATIONS = 310_000


def main():
    if len(sys.argv) != 2 or not sys.argv[1].strip():
        print("Usage: python create_teacher.py <username>")
        return 1

    username = sys.argv[1].strip()
    password = getpass.getpass("Teacher password: ")
    confirmation = getpass.getpass("Confirm password: ")
    if len(password) < 12:
        print("Use a password with at least 12 characters.")
        return 1
    if password != confirmation:
        print("Passwords do not match.")
        return 1

    credentials_path = Path(
        os.environ.get("TEACHER_CREDENTIALS_FILE", Path(__file__).parent / "teachers.json")
    )
    try:
        credentials = json.loads(credentials_path.read_text())
    except FileNotFoundError:
        credentials = {"teachers": {}}
    except (OSError, json.JSONDecodeError) as error:
        print(f"Cannot read teacher credentials: {error}")
        return 1

    if not isinstance(credentials, dict) or not isinstance(credentials.get("teachers"), dict):
        print("Teacher credentials must contain a teachers object.")
        return 1

    salt = secrets.token_bytes(16)
    password_hash = hashlib.pbkdf2_hmac(
        "sha256", password.encode(), salt, PASSWORD_ITERATIONS
    )
    credentials["teachers"][username] = {
        "salt": salt.hex(),
        "password_hash": password_hash.hex(),
    }
    credentials_path.parent.mkdir(parents=True, exist_ok=True)
    credentials_path.write_text(json.dumps(credentials, indent=2) + "\n")
    credentials_path.chmod(0o600)
    print(f"Teacher account '{username}' saved to {credentials_path}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())