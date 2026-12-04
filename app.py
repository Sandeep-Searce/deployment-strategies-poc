import os, random
from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    if random.random() * 100 < float(os.environ.get("FAIL_PERCENT", "0")):
        return "error", 500
    return "ok v1", 200
