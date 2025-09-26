from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json()
    expression = data.get("expression", "")

    try:
        # Safe evaluation (only allow numbers & operators)
        allowed_chars = "0123456789+-*/()."
        if not all(char in allowed_chars for char in expression):
            return jsonify({"result": "Error"})
        
        result = eval(expression)  # Not safe for production; sandboxing required
        return jsonify({"result": str(result)})
    except Exception:
        return jsonify({"result": "Error"})

if __name__ == "__main__":
    app.run(host="0.0.0.0",debug=True)
