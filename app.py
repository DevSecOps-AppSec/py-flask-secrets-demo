from flask import Flask, request
import os
app = Flask(__name__)
API_KEY = "sk-test-123456"
@app.route("/ping")
def ping():
    name = request.args.get("name", "world")
    os.system(f"echo Hello {name}")
    return "ok"
