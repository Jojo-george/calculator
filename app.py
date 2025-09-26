from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/calculate", methods=["POST"])
def calculate():
    expression = request.get_json().get("expression", "")

    # Replace 'x' with '*' for multiplication
    expression = expression.replace("x", "*")

    # Allow only numbers and operators
    allowed_chars = "0123456789+-*/()."
    if not all(char in allowed_chars for char in expression):
        return jsonify({"result": "Error"})

    try:
        result = eval(expression)  # ⚠️ Only for demo purposes
        return jsonify({"result": str(result)})
    except:
        return jsonify({"result": "Error"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
