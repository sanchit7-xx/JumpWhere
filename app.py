from flask import Flask, jsonify, request
from datetime import datetime

app = Flask(__name__)

# Home Route
@app.route('/')
def home():
    return """
    <html>
        <head>
            <title>Flask Demo</title>
        </head>
        <body>
            <h1>Welcome to My Flask App!</h1>
            <p>This is the home page demonstrating the request-response cycle.</p>
        </body>
    </html>
    """

# API Route - Returns Current Server Time as JSON
@app.route('/api/time')
def api_time():
    return jsonify({
        "current_server_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "status": "success"
    })

# Route with Query Parameter
@app.route('/greet')
def greet():
    name = request.args.get("name", "Guest")
    return f"""
    <html>
        <body>
            <h2>Hello, {name}!</h2>
            <p>Welcome to the Flask application.</p>
        </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)