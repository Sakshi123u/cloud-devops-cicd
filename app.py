from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>Cloud DevOps CI/CD Project</title>
        </head>
        <body style="font-family: Arial; text-align: center; padding: 50px;">
            <h1>Welcome to my Cloud DevOps Project!</h1>
            <h2>Application Successfully Deployed</h2>
            <p>Powered by Python Flask, Docker and AWS EC2.</p>
            <p>Automated using GitHub Actions CI/CD Pipeline.</p>
        </body>
    </html>
    """

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "Cloud DevOps CI/CD"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
