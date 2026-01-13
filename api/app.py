from flask import Flask, request, escape
import hashlib
import subprocess
import os

app = Flask(name)

 
ADMIN_PASSWORD = os.environ["ADMIN_PASSWORD"]

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

@app.route("/login")
def login():
    username = request.args.get("username", "")
    password = request.args.get("password", "")

    if username == "admin" and hash_password(password) == hash_password(ADMIN_PASSWORD):
        return "Logged in"
    return "Invalid credentials", 401


@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")

    # ✔ No shell=True (Trivy + security)
    try:
        result = subprocess.check_output(
            ["ping", "-c", "1", host],
            stderr=subprocess.DEVNULL,
            timeout=3
        )
        return result
    except Exception:
        return "Ping failed", 400


@app.route("/hello")
def hello():
    name = escape(request.args.get("name", "user"))
    return f"<h1>Hello {name}</h1>"


if name == "main":
    # ✔ Debug disabled (Trivy misconfiguration)
    app.run(host="0.0.0.0", port=5000, debug=False)