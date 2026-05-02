from flask import Flask, request, jsonify
import subprocess
import os

app = Flask(__name__)

# Start in Desktop
desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
if os.path.exists(desktop_path):
    os.chdir(desktop_path)

@app.route("/")
def home():
    return open("index.html").read()

@app.route("/run", methods=["POST"])
def run_command():
    command = request.json.get("command")

    try:
        result = subprocess.check_output(
            command,
            shell=True,
            stderr=subprocess.STDOUT
        )
        return jsonify({"output": result.decode(errors="ignore")})
    except subprocess.CalledProcessError as e:
        return jsonify({"output": e.output.decode(errors="ignore")})

app.run(port=5000, debug=True)
