# app.py
import os
from flask import Flask

app = Flask(__name__)

pod_name = os.environ.get("HOSTNAME")  # Kubernetes sets pod hostname automatically

@app.route("/demo")
def demo():
    return f"Hello from pod {pod_name}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)