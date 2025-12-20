# app.py
from flask import Flask, request, make_response

app = Flask(__name__)

@app.route("/")
def home():
    # VULNERABILITY: This directly reflects user input without sanitization
    # An attacker can pass ?name=<script>alert(1)</script>
    user_input = request.args.get('name', 'Guest')
    
    html_content = f"""
    <html>
        <body>
            <h1>Welcome to our site!</h1>
            <p>Hello, {user_input}</p> 
        </body>
    </html>
    """
    response = make_response(html_content)
    # Set Content Security Policy header to prevent XSS and other injection attacks
    # 'default-src 'self'' allows resources to be loaded only from the same origin.
    response.headers['Content-Security-Policy'] = "default-src 'self'"
    return response

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
