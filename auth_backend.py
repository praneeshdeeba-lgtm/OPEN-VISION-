import json
import re
import time
import sqlite3
import secrets
import hashlib
import hmac
import urllib.request
import urllib.error
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from http.cookies import SimpleCookie
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB = ROOT / "data" / "open_vision_auth.db"
MODEL_URL = "http://127.0.0.1:8081/v1/chat/completions"
SESSION_LIFETIME = 7 * 24 * 60 * 60
MAX_BODY = 8192
LIMITS = {}

ALLOWED_ORIGINS = {
    "http://127.0.0.1:8000",
    "http://localhost:8000",
}

def connect():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con

def password_check(password, stored):
    try:
        salt, expected = stored.split(":")
        actual = hashlib.scrypt(
            password.encode(),
            salt=bytes.fromhex(salt),
            n=16384, r=8, p=1
        ).hex()
        return hmac.compare_digest(actual, expected)
    except Exception:
        return False

def hash_token(token):
    return hashlib.sha256(token.encode()).hexdigest()

def limited(ip, action, maximum, seconds):
    now = time.time()
    key = (ip, action)
    history = [t for t in LIMITS.get(key, []) if now - t < seconds]
    if len(history) >= maximum:
        LIMITS[key] = history
        return True
    history.append(now)
    LIMITS[key] = history
    return False

class Handler(BaseHTTPRequestHandler):

    def send_json(self, data, status=200, cookie=None, clear=False):
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Length", str(len(body)))

        if cookie:
            secure = "; Secure" if self.headers.get(
                "X-Forwarded-Proto", ""
            ).lower() == "https" else ""
            self.send_header(
                "Set-Cookie",
                f"ov_session={cookie}; HttpOnly; SameSite=Strict; Path=/; Max-Age={SESSION_LIFETIME}{secure}"
            )

        if clear:
            self.send_header(
                "Set-Cookie",
                "ov_session=; HttpOnly; SameSite=Strict; Path=/; Max-Age=0" + ("; Secure" if self.headers.get("X-Forwarded-Proto", "").lower() == "https" else "")
            )

        self.end_headers()
        self.wfile.write(body)

    def read_payload(self):
        length = int(self.headers.get("Content-Length", "0"))
        if length < 1 or length > MAX_BODY:
            raise ValueError("Invalid request size")
        return json.loads(self.rfile.read(length))

    def user(self):
        cookie = SimpleCookie()
        try:
            cookie.load(self.headers.get("Cookie", ""))
            token = cookie["ov_session"].value
        except Exception:
            return None

        with connect() as con:
            row = con.execute("""
                SELECT users.id, users.username, users.role, users.status
                FROM sessions
                JOIN users ON users.id = sessions.user_id
                WHERE sessions.token_hash = ?
                AND sessions.expires_at > ?
            """, (hash_token(token), int(time.time()))).fetchone()

        return dict(row) if row else None

    def require_admin(self):
        u = self.user()
        return u if u and u["role"] == "admin" else None

    def do_GET(self):
        path = self.path.split("?", 1)[0]

        if path == "/api/status":
            return self.send_json({
                "status": "online",
                "platform": "OPEN VISION",
                "assistant": "NOVA",
                "model": "local"
            })

        if path in ("/api/nodes", "/api/knowledge", "/api/feedback"):
            return self.send_json([])

        if path == "/api/auth/status":
            u = self.user()
            return self.send_json({
                "authenticated": bool(
                    u and u["role"] == "user" and u["status"] == "approved"
                ),
                "username": u["username"] if u else None
            })

        if path == "/api/admin/pending":
            if not self.require_admin():
                return self.send_json({"error": "Admin login required"}, 401)

            with connect() as con:
                rows = con.execute("""
                    SELECT id, username, email, created_at
                    FROM users
                    WHERE role='user' AND status='pending'
                    ORDER BY id
                """).fetchall()

            return self.send_json([dict(row) for row in rows])

        if path == "/" or path == "/index.html":
            html = (ROOT / "static" / "index.html").read_text()
            extra = """
<div style="position:fixed;top:12px;right:12px;z-index:9999">
<a href="/account" style="color:#70e8ee">REGISTER / LOGIN</a>
&nbsp; · &nbsp;
<a href="/admin" style="color:#70e8ee">ADMIN</a>
</div>
<script>
(async()=>{
 const form=document.getElementById('chatForm');
 try{
  const r=await fetch('/api/auth/status');
  const d=await r.json();
  if(!d.authenticated && form){
   const p=document.createElement('p');
   p.textContent='NOVA chat requires an approved account. Register or sign in first.';
   p.style.color='#f1c879';
   form.before(p);
   form.querySelectorAll('input,button').forEach(x=>x.disabled=true);
  }
 }catch(e){}
})();
</script>
"""
            html = html.replace("</body>", extra + "</body>")
            body = html.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        if path == "/account":
            return self.serve("account.html")

        if path == "/admin":
            return self.serve("admin.html")

        self.send_error(404)

    def serve(self, filename):
        path = ROOT / "static" / filename
        if not path.is_file():
            return self.send_json({"error": "Page not installed yet"}, 404)
        body = path.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        path = self.path.split("?", 1)[0]
        ip = self.client_address[0]
        origin = self.headers.get("Origin", "").rstrip("/")

        if origin not in ALLOWED_ORIGINS:
            return self.send_json({"error": "Invalid request origin"}, 403)

        try:
            data = self.read_payload()
        except Exception:
            return self.send_json({"error": "Invalid request"}, 400)

        if path == "/api/register":
            if limited(ip, "register", 5, 3600):
                return self.send_json({"error": "Too many attempts"}, 429)

            username = str(data.get("username", "")).strip()
            email = str(data.get("email", "")).strip().lower()
            password = str(data.get("password", ""))

            if not re.fullmatch(r"[A-Za-z0-9_]{3,24}", username):
                return self.send_json({"error": "Username must be 3–24 letters, numbers or underscores"}, 400)

            if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
                return self.send_json({"error": "Enter a valid email"}, 400)

            if len(password) < 12 or len(password) > 128:
                return self.send_json({"error": "Password must be 12–128 characters"}, 400)

            salt = secrets.token_bytes(16)
            digest = hashlib.scrypt(
                password.encode(), salt=salt,
                n=16384, r=8, p=1
            )
            stored = salt.hex() + ":" + digest.hex()

            try:
                with connect() as con:
                    con.execute("""
                        INSERT INTO users
                        (username,email,password_hash,role,status)
                        VALUES(?,?,?,'user','pending')
                    """, (username, email, stored))

                return self.send_json({
                    "message": "Registration submitted. Wait for administrator approval."
                }, 201)

            except sqlite3.IntegrityError:
                return self.send_json({
                    "error": "Username or email is already registered"
                }, 409)

        if path in ("/api/login", "/api/admin/login"):
            if limited(ip, "login", 10, 900):
                return self.send_json({"error": "Too many login attempts"}, 429)

            username = str(data.get("username", "")).strip()
            password = str(data.get("password", ""))
            admin_login = path == "/api/admin/login"

            with connect() as con:
                row = con.execute(
                    "SELECT * FROM users WHERE username=?", (username,)
                ).fetchone()

            if not row or not password_check(password, row["password_hash"]):
                return self.send_json({"error": "Invalid username or password"}, 401)

            if admin_login and row["role"] != "admin":
                return self.send_json({"error": "Administrator account required"}, 403)

            if not admin_login and (
                row["role"] != "user" or row["status"] != "approved"
            ):
                return self.send_json({
                    "error": "Your account is waiting for approval"
                }, 403)

            token = secrets.token_urlsafe(32)

            with connect() as con:
                con.execute("""
                    INSERT INTO sessions(token_hash,user_id,expires_at)
                    VALUES(?,?,?)
                """, (
                    hash_token(token),
                    row["id"],
                    int(time.time()) + SESSION_LIFETIME
                ))

            return self.send_json({
                "message": "Login successful",
                "username": row["username"]
            }, cookie=token)

        if path == "/api/logout":
            cookie = SimpleCookie()
            try:
                cookie.load(self.headers.get("Cookie", ""))
                token = cookie["ov_session"].value
                with connect() as con:
                    con.execute(
                        "DELETE FROM sessions WHERE token_hash=?",
                        (hash_token(token),)
                    )
            except Exception:
                pass

            return self.send_json({"message": "Logged out"}, clear=True)

        if path == "/api/admin/decision":
            if not self.require_admin():
                return self.send_json({"error": "Admin login required"}, 401)

            try:
                uid = int(data.get("user_id"))
            except Exception:
                return self.send_json({"error": "Invalid user ID"}, 400)

            decision = data.get("decision")

            with connect() as con:
                if decision == "approve":
                    cur = con.execute("""
                        UPDATE users SET status='approved'
                        WHERE id=? AND role='user' AND status='pending'
                    """, (uid,))
                elif decision == "reject":
                    cur = con.execute("""
                        DELETE FROM users
                        WHERE id=? AND role='user' AND status='pending'
                    """, (uid,))
                else:
                    return self.send_json({"error": "Invalid decision"}, 400)

            if cur.rowcount == 0:
                return self.send_json({"error": "Pending account not found"}, 404)

            return self.send_json({"message": "Account " + decision + "d"})

        if path == "/api/nova/chat":
            u = self.user()
            if not u or u["role"] != "user" or u["status"] != "approved":
                return self.send_json({"error": "Approved login required"}, 401)

            if limited(ip, "chat", 20, 60):
                return self.send_json({"error": "Chat rate limit reached"}, 429)

            message = str(data.get("message", "")).strip()
            if not message:
                return self.send_json({"error": "Empty message"}, 400)
            if len(message) > 4000:
                return self.send_json({"error": "Message too long"}, 400)

            request_data = {
                "messages": [
                    {
                        "role": "system",
                        "content": (
                            "You are NOVA, the local intelligence of OPEN VISION. "
                            "Be helpful, thoughtful and honest. "
                            "Learn from approved corrections. "
                            "Never claim to know something you do not know."
                        )
                    },
                    {"role": "user", "content": message}
                ],
                "temperature": 0.7,
                "max_tokens": 300,
                "stream": False
            }

            req = urllib.request.Request(
                MODEL_URL,
                data=json.dumps(request_data).encode(),
                headers={"Content-Type": "application/json"},
                method="POST"
            )

            try:
                with urllib.request.urlopen(req, timeout=180) as response:
                    result = json.loads(response.read())
                return self.send_json({
                    "reply": result["choices"][0]["message"]["content"]
                })
            except Exception:
                return self.send_json({
                    "error": "NOVA model server unavailable"
                }, 502)

        return self.send_json({"error": "Not found"}, 404)

    def log_message(self, fmt, *args):
        print("[OPEN VISION]", fmt % args)


print("OPEN VISION authentication backend starting...")
print("Website: http://127.0.0.1:8000")
server = ThreadingHTTPServer(("127.0.0.1", 8000), Handler)
server.serve_forever()
