import hashlib
import hmac
import os

ITERATIONS = 200_000

def hash_password(password: str) -> str:
    salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, ITERATIONS
    )
    # Store algorithm, iteration count, salt and digest together.
    return f"pbkdf2_sha256${ITERATIONS}${salt.hex()}${digest.hex()}"

def verify_password(password: str, saved: str) -> bool:
    algorithm, iterations, salt_hex, digest_hex = saved.split("$")
    if algorithm != "pbkdf2_sha256":
        return False
    candidate = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"),
        bytes.fromhex(salt_hex), int(iterations)
    )
    return hmac.compare_digest(candidate.hex(), digest_hex)

# Salt prevnts identical Passwords from having identical stored hashes
# PBKDF2 is deliberately slow and making ofline password guesing more expensive
