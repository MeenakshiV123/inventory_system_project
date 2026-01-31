import hashlib
from database import get_connection

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def login(username, password):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT user_id, password_hash FROM users WHERE username=%s",
        (username,)
    )
    user = cur.fetchone()

    if user and user[1] == hash_password(password):
        log_action(user[0], "LOGIN SUCCESS")
        print("✅ Login successful")
        return user[0]

    print("❌ Invalid credentials")
    return None

def log_action(user_id, action):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO audit_logs (user_id, action) VALUES (%s, %s)",
        (user_id, action)
    )
    conn.commit()
    conn.close()
