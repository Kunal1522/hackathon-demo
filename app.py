# app.py
from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    # VULNERABILITY: This directly reflects user input without sanitization
    # An attacker can pass ?name=<script>alert(1)</script>
    user_input = request.args.get('name', 'Guest')
    
    return f"""
    <html>
        <body>
            <h1>Welcome to our site!</h1>
            <p>Hello, {user_input}</p> 
        </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
