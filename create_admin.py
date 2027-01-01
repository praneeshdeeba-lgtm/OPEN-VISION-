import sqlite3
import hashlib
import secrets
import getpass
from pathlib import Path

Path("data").mkdir(exist_ok=True)

username = "admin"
email = "admin@openvision.local"

password = getpass.getpass("Create administrator password (minimum 14 characters): ")
confirm = getpass.getpass("Confirm administrator password: ")

if len(password) < 14:
    raise SystemExit("Password must contain at least 14 characters.")

if password != confirm:
    raise SystemExit("Passwords do not match.")

salt = secrets.token_bytes(16)
digest = hashlib.scrypt(password.encode(), salt=salt, n=16384, r=8, p=1)
password_hash = salt.hex() + ":" + digest.hex()

con = sqlite3.connect("data/open_vision_auth.db")

try:
    con.execute("""
        INSERT INTO users(username,email,password_hash,role,status)
        VALUES(?,?,?,?,?)
    """, (username,email,password_hash,"admin","approved"))
    con.commit()
    print("Administrator account created successfully.")
    print("Username: admin")
    print("Role: administrator")
except sqlite3.IntegrityError:
    print("An administrator account already exists. No changes made.")
finally:
    con.close()
