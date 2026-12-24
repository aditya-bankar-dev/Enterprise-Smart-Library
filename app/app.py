from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to Smart Library Management System",
        "status": "Application Running Successfully"
    })

@app.route("/books")
def books():
    return jsonify({
        "books": [
            {"id": 1, "name": "Python Programming"},
            {"id": 2, "name": "Java Programming"},
            {"id": 3, "name": "Operating System"}
        ]
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
