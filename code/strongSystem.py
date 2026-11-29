import hashlib
import hmac
from contextlib import closing


def authenticate(connection, username, password):
    with closing(connection.cursor()) as cursor:
        cursor.execute(
            "SELECT username, role, password_hash FROM users WHERE username = %s",
            (username,),
        )
        row = cursor.fetchone()
    if row is None or not password:
        return None
    algorithm, iterations, salt, digest = row[2].split("$")
    if algorithm != "pbkdf2_sha256" or iterations != "600000":
        return None
    actual = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), 600000)
    if hmac.compare_digest(actual.hex(), digest):
        return row[:2]
    return None


def search(connection, role, table, identifier):
    queries = {
        "users": "SELECT username, role, email FROM users WHERE user_id = %s",
        "products": "SELECT name, price, description FROM products WHERE product_id = %s",
    }
    if role == "admin":
        queries["private_records"] = (
            "SELECT record_id, title, secret_value FROM private_records WHERE record_id = %s"
        )
    if table not in queries:
        raise PermissionError
    identifier = identifier.strip()
    if not identifier.isascii() or not identifier.isdecimal() or len(identifier) > 10:
        raise ValueError
    with closing(connection.cursor(dictionary=True)) as cursor:
        cursor.execute(queries[table] + " LIMIT 1", (int(identifier),))
        return cursor.fetchall()
