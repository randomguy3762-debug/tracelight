import os
from flask import Flask, send_from_directory

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "www")
app = Flask(__name__)

@app.route("/")
def index():
    return send_from_directory(D, "index.html")

@app.route("/<path:p>")
def files(p):
    return send_from_directory(D, p)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
