
import hashlib
import hmac
import secrets
import sqlite3

from database import operations



HASH_NAME = "sha256"
ITERATIONS = 200000
SALT_LENGTH = 16



def hash_password(password):

   
    salt = secrets.token_bytes(SALT_LENGTH)

   
    password_hash = hashlib.pbkdf2_hmac(
        HASH_NAME,
        password.encode("utf-8"),
        salt,
        ITERATIONS
    )

   
    return salt.hex() + "$" + password_hash.hex()


def verify_password(password, stored_hash):

    try:
        salt_hex, hash_hex = stored_hash.split("$", 1)

        salt = bytes.fromhex(salt_hex)
        expected_hash = bytes.fromhex(hash_hex)

        
        actual_hash = hashlib.pbkdf2_hmac(
            HASH_NAME,
            password.encode("utf-8"),
            salt,
            ITERATIONS
        )

       
        return hmac.compare_digest(
            actual_hash,
            expected_hash
        )

    except (ValueError, TypeError):
        return False



def register_user(username, password, name):

    username = username.strip().lower()
    name = name.strip()

   
    if not username or not password or not name:
        return False, "All fields are required."

    if len(username) < 3:
        return False, "Username must contain at least 3 characters."

    if len(password) < 8:
        return False, "Password must contain at least 8 characters."

  
    existing_student = operations.get_student_by_username(
        username
    )

    if existing_student:
        return False, "Username already exists."
    password_hash = hash_password(password)

    try:
        student_id = operations.create_student(
            username,
            password_hash,
            name
        )

        return True, student_id

    except sqlite3.IntegrityError:
        return False, "Username already exists."



def login_user(username, password):

    username = username.strip().lower()

    if not username or not password:
        return None

    # Find student using username
    student = operations.get_student_by_username(
        username
    )

    if not student:
        return None

    # Verify password
    if verify_password(
        password,
        student["password_hash"]
    ):
        return student

    return None




if __name__ == "__main__":

    print("\nUNISPHERE AUTHENTICATION TEST")

    test_password = "Campus@123"

    stored_hash = hash_password(test_password)

    print("\nOriginal password:", test_password)
    print("Stored password hash:", stored_hash)

    print(
        "\nCorrect password:",
        verify_password(test_password, stored_hash)
    )

    print(
        "Incorrect password:",
        verify_password("WrongPassword", stored_hash)
    )
