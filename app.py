import os
from flask import Flask, jsonify

app = Flask(__name__)

APP_ENV = os.getenv("APP_ENV", "development")
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")


@app.route("/")
def home():
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Docker CI/CD Lab</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background: #101827;
                color: white;
                text-align: center;
                padding: 80px 20px;
            }}
            .card {{
                max-width: 550px;
                margin: auto;
                padding: 35px;
                background: #1e293b;
                border-radius: 15px;
            }}
            .status {{ color: #4ade80; }}
        </style>
    </head>
    <body>
        <div class="card">
            <h1>Docker CI/CD Lab</h1>
            <h2 class="status">Applications Running</h2>
            <p>Environment: <strong>{APP_ENV}</strong></p>
            <p>Version: <strong>{APP_VERSION}</strong></p>
            <p>Deployment managed through CI/CD.</p>
        </div>
    </body>
    </html>
    """


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "environment": APP_ENV,
        "version": APP_VERSION
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
