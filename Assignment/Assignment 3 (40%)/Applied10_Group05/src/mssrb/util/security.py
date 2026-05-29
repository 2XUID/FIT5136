"""
Provide local password hashing helpers for the terminal application.

The project stores password hashes in CSV files and does not implement password
change or reset workflows because those features are outside confirmed scope.
"""

from hashlib import pbkdf2_hmac, sha256
from hmac import compare_digest
from secrets import token_hex

PBKDF2_ALGORITHM = "sha256"
PBKDF2_ITERATIONS = 120_000
PBKDF2_SALT_BYTES = 16
PBKDF2_PREFIX = "pbkdf2_sha256"


def hash_password(password: str) -> str:
    """
    Return a salted PBKDF2 password hash suitable for CSV storage.

    password is the plain-text password. The returned string contains the
    algorithm prefix, iteration count, salt, and digest for verification.
    """
    salt = token_hex(PBKDF2_SALT_BYTES)
    digest = _pbkdf2_digest(password, salt, PBKDF2_ITERATIONS)
    return f"{PBKDF2_PREFIX}${PBKDF2_ITERATIONS}${salt}${digest}"


def verify_password(password: str, password_hash: str) -> bool:
    """
    Return True when the supplied password matches the stored hash.

    password is the plain-text login input, and password_hash is the value read
    from CSV. Legacy SHA-256 hashes are still accepted for migration support.
    """
    if password_hash.startswith(f"{PBKDF2_PREFIX}$"):
        try:
            _prefix, iterations, salt, expected = password_hash.split("$", 3)
            candidate = _pbkdf2_digest(password, salt, int(iterations))
        except (TypeError, ValueError):
            return False
        return compare_digest(candidate, expected)
    return compare_digest(_legacy_sha256(password), password_hash)


def password_needs_rehash(password_hash: str) -> bool:
    """
    Return True for legacy hashes or older PBKDF2 cost settings.

    password_hash is the stored hash text. A True result means the account can
    be upgraded to the current PBKDF2 format after a successful login.
    """
    if not password_hash.startswith(f"{PBKDF2_PREFIX}$"):
        return True
    try:
        _prefix, iterations, _salt, _digest = password_hash.split("$", 3)
        return int(iterations) < PBKDF2_ITERATIONS
    except ValueError:
        return True


def _pbkdf2_digest(password: str, salt: str, iterations: int) -> str:
    """
    Return a PBKDF2-HMAC digest encoded as hexadecimal text.

    password is encoded as UTF-8, salt is hexadecimal text, and iterations is
    the PBKDF2 work factor used for the digest.
    """
    return pbkdf2_hmac(
        PBKDF2_ALGORITHM,
        password.encode("utf-8"),
        bytes.fromhex(salt),
        iterations,
    ).hex()


def _legacy_sha256(password: str) -> str:
    """
    Return the previous deterministic SHA-256 hash for migration support.

    password is the plain-text password. The returned hex digest is used only
    to verify older seeded or stored account hashes.
    """
    return sha256(password.encode("utf-8")).hexdigest()
