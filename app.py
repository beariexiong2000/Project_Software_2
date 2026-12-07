# app.py receives request from player and check what they want, and calls the logics and function 
# Code organization:
# -common tool + helper function + url&api + RUN SERVER 

# 0 import tools relating to python and flask
#   -converting python dictionaries into json strings and return to frontend 
#   -handle filestems path cross platforms, avoid error

import json
from pathlib import Path
from flask import Flask, jsonify, request, send_from_directory

# 1.1 create the Flask application
app = Flask(__name__)

# 1.2 link the folder to the location & set paths to files
BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent
html_dir = PROJECT_DIR / "static" / "html"
save_file = BASE_DIR / "savegame.json"

# 2 constants: texts variables 
age_reject = "Sorry, this game is not suitable for minors who are under 12 years old)."
invalid_msg = "Please enter a valid age or name."

endings = {
    "best": "Best partnership. The team start their journey as trust and equal companions.",
    "good": "Good cooperation. The team functions like a professional group in the beginning.",
    "forced": "Forced team. The team walk into the journey under tension and mistrust.",
}

# 3 Helper function: age check
#   Is it empty/number/integer/positive number? 
def is_age_number(age):
     
    if age is None or str(age).strip() == "":
        return False
    if not isinstance(age, (int, float)):
        return False
    if not isinstance(age, int):
        return False
    if age <= 0:
        return False

    return True

# helper function: trust score
def is_valid_score(score):
    return (
        isinstance(score, (int, float))
        and not isinstance(score, bool)
        and 0 <= score <= 20
    )

# 4 HTML page routes (8) 
# send the index page to browser
@app.route("/", methods=["GET"])
def index():
  return send_from_directory(html_dir, "index.html")

# send homepage to browser
@app.route("/home", methods=["GET"])
def home():
  return send_from_directory(html_dir, "home.html")

# send guide page to browser
@app.route("/guide", methods=["GET"])
def guide():
  return send_from_directory(html_dir, "guide.html")

# send chapter 1&2&3 to browser
@app.route("/chapter-1", methods=["GET"])
def chapter_1():
  return send_from_directory(html_dir, "chapterOne.html")


@app.route("/chapter-2", methods=["GET"])
def chapter_2():
  return send_from_directory(html_dir, "chapterTwo.html")


@app.route("/chapter-3", methods=["GET"])
def chapter_3():
  return send_from_directory(html_dir, "chapterThree.html")


# send status page
@app.route("/status", methods=["GET"])
def status():
  return send_from_directory(html_dir, "status.html")

# send game result page 
@app.route("/game_result", methods=["GET"])
def game_result():
  return send_from_directory(html_dir, "game_result.html")


# 5 API
# 5.1 age-limitation check  
@app.route("/api/age-check", methods=["POST"])
def age_check():
  data = request.get_json(silent=True)
  if not isinstance(data, dict):
    return jsonify({"valid": False, "message": invalid_msg}), 400

  name = data.get("name")
  age = data.get("age")

# data does not meet the requirement
  if not isinstance(name, str) or not name.strip():
    return jsonify({"valid": False, "message": invalid_msg}), 400

  if not is_age_number(age) or age <= 0:
    return jsonify({"valid": False, "message": invalid_msg}), 400

  if age < 12:
    return jsonify({"valid": False, "message": age_reject}), 400

# The sucessful validation result
  return jsonify({"valid": True}), 200

# 5.2 API sava game + error handling
@app.route("/api/save", methods=["POST"])
def save_game():
  data = request.get_json(silent=True)
  if not isinstance(data, dict):
    return jsonify({"message": "Failed to save game data."}), 500

  try:
    with open(save_file, "w") as f:
      json.dump(data, f)
    return jsonify({"message": "Data received"}), 200
  except OSError:
    return jsonify({"message": "Failed to save game data."}), 500


# 5.3 API load game (resume)
@app.route("/api/load", methods=["GET"])
def load_game():
  if not save_file.exists():
    return jsonify({"message": "No saved game found"}), 404

  try:
    with open(save_file, "r") as f:
      data = json.load(f)
    return jsonify(data), 200
  except (OSError, json.JSONDecodeError):
    return jsonify({"message": "Failed to load saved game data."}), 500

# 5.4 API: calculate game result
@app.route("/api/result", methods=["POST"])
def result():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"message": "Invalid score data."}), 400

    wukong = data.get("wukong")
    bajay = data.get("bajay")
    sandy = data.get("sandy")

    if not (
        is_valid_score(wukong)
        and is_valid_score(bajay)
        and is_valid_score(sandy)
    ):
        return jsonify({"message": "Invalid scores."}), 400

    total = wukong + bajay + sandy
    percent = int((total / 60) * 100 + 0.5)

    if total >= 50:
        ending = endings["best"]
    elif total >= 40:
        ending = endings["good"]
    else:
        ending = endings["forced"]

    return jsonify({
        "totalTrust": total,
        "trustPercent": percent,
        "ending": ending,
    }), 200

# run server
if __name__ == "__main__":
  app.run(host="127.0.0.1", port=5001, debug=True)