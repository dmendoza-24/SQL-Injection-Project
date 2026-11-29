import hashlib

tables = ["users", "products"]

def prepare_query(table:str, id)->str:
    if table == "users":
        # Fault: Does not prepare query, just appends input
        query = ("SELECT username, role, email FROM users " +
                 "WHERE user_id = '" + f'{id}' + "';")
    elif table == "products":
        # Fault: Does not prepare query, just appends input
        query = ("SELECT name, price, description FROM products " +
                 "WHERE product_id = '" + f'{id}' + "';")
    else:
        raise ValueError("Invalid table name provided.")
    return query

def execute_query(connection, query:str):
    cursor = connection.cursor()
    # Fault: Executes a non-prepared query
    cursor.execute(query)
    # Fault: does not limit/restrict query response
    response = cursor.fetchall()
    while cursor.nextset():
        response = response + cursor.fetchall()
    cursor.close()
    return response

def authenticate(connection, username, password):
    if not username.strip() or not password:
        return None
    # Fault: stores salts in code rather than hiding them in database
    salts = {
        'daniel': '86e6fd41b7c7a4c19d84a44eee2185ab',
        'dev': '9ac54092c55a3e1415e1754bd15c04ac',
        'everett': '64bf089624255cf4d060b64bbe5412bf',
        'nikhil': '0809b7b4f8c9242224f0aecc622708c8'
    }
    digest = hashlib.pbkdf2_hmac(
            "sha256", password.encode(), bytes.fromhex(salts.get(username, "")), 600000).hex()
    attempt = "pbkdf2_sha256$600000$" + salts.get(username, "") + "$" + str(digest)
    with connection.cursor() as cursor:
        # Fault: Does not prepare query, just appends input
        query = (f"SELECT username, role, password_hash FROM users WHERE username = '{username}' " +
            f"AND password_hash = '{attempt}'")
        cursor.execute(query)
        rows = cursor.fetchall()
    if rows is not None and len(rows) != 0:
        return rows[0][:2]
    return None