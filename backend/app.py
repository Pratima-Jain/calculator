from flask import Flask, request, jsonify
from flask_cors import CORS
import math

HISTORY_FILE = "history_data.txt"

app = Flask(__name__)
CORS(app)  # Allow requests from frontend (localhost)

# Only allow safe functions in eval
SAFE_GLOBALS = {
    "__builtins__": None,
    "abs": abs,
    "round": round,
    "math": math  # Allows math.sqrt, math.pow, etc.
}

# Save a calculation to history
def save_to_history(expression, result):
    with open(HISTORY_FILE, "a") as file:
        file.write(f"{expression} = {result}\n")

# 🧠 Handle calculation requests
@app.route("/calculate", methods=["POST"])
def calculate_route():
    data = request.json
    expression = data.get("expression")

    if not expression:
        return jsonify({"error": "No expression provided"}), 400

    try:
        result = eval(expression, SAFE_GLOBALS)
        if int(result) == result:
            result = int(result)
        save_to_history(expression.strip(), result)
        return jsonify({"result": result})
    except ZeroDivisionError:
        return jsonify({"error": "Division by zero"}), 400
    except Exception:
        return jsonify({"error": "Invalid expression"}), 400

# 📜 Return the calculation history
@app.route("/history", methods=["GET"])
def show_history():
    try:
        with open(HISTORY_FILE, "r") as file:
            lines = file.readlines()
        return jsonify({"history": [line.strip() for line in lines]})
    except FileNotFoundError:
        return jsonify({"history": []})

# 🧹 Clear the history
@app.route("/clear", methods=["POST"])
def clear_history():
    open(HISTORY_FILE, "w").close()
    return jsonify({"message": "History cleared!"})

# 🏃 Run the app
if __name__ == "__main__":
    app.run(debug=True)
