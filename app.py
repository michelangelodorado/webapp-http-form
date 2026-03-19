from flask import Flask, request, redirect, url_for, session, render_template_string

app = Flask(__name__)
app.secret_key = "change-me-in-production"

# Demo users (username: password)
USERS = {
    "admin": "admin",
    "user": "password",
}

LOGIN_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Login</title>
    <style>
        body { font-family: Arial, sans-serif; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; background: #f0f2f5; }
        .login-box { background: white; padding: 40px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); width: 320px; }
        .login-box h2 { margin-top: 0; text-align: center; }
        .login-box input[type=text], .login-box input[type=password] { width: 100%; padding: 10px; margin: 8px 0; border: 1px solid #ddd; border-radius: 4px; box-sizing: border-box; }
        .login-box button { width: 100%; padding: 10px; background: #0070f3; color: white; border: none; border-radius: 4px; cursor: pointer; font-size: 16px; }
        .login-box button:hover { background: #005bb5; }
        .error { color: red; text-align: center; margin-bottom: 10px; }
    </style>
</head>
<body>
    <div class="login-box">
        <h2>Login</h2>
        <p style="text-align:center;color:#666;margin-top:0;font-size:14px;">Form-Based Authentication</p>
        {% if error %}<div class="error">{{ error }}</div>{% endif %}
        <form method="POST" action="/login">
            <input type="text" name="username" placeholder="Username" required autofocus>
            <input type="password" name="password" placeholder="Password" required>
            <button type="submit">Sign In</button>
        </form>
    </div>
</body>
</html>
"""

HOME_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Home</title>
    <style>
        body { font-family: Arial, sans-serif; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; background: #f0f2f5; }
        .home-box { background: white; padding: 40px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); text-align: center; }
        .home-box a { display: inline-block; margin-top: 20px; padding: 10px 20px; background: #e00; color: white; text-decoration: none; border-radius: 4px; }
        .home-box a:hover { background: #b00; }
    </style>
</head>
<body>
    <div class="home-box">
        <h2>Welcome, {{ username }}!</h2>
        <p>You are authenticated via HTTP form-based login.</p>
        <a href="/logout">Logout</a>
    </div>
</body>
</html>
"""


@app.route("/")
def index():
    if "username" in session:
        return render_template_string(HOME_PAGE, username=session["username"])
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        if USERS.get(username) == password:
            session["username"] = username
            return redirect(url_for("index"))
        return render_template_string(LOGIN_PAGE, error="Invalid username or password")
    return render_template_string(LOGIN_PAGE, error=None)


@app.route("/logout")
def logout():
    session.pop("username", None)
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
