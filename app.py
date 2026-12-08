from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


def calculate(a, b, operation):
    if operation == "add":
        return a + b

    if operation == "subtract":
        return a - b

    if operation == "multiply":
        return a * b

    if operation == "divide":
        if b == 0:
            raise ValueError("Division par zero")
        return a / b

    raise ValueError("Operation inconnue")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/api/calculate", methods=["POST"])
def api_calculate():
    try:
        data = request.get_json()
        result = calculate(
            float(data["a"]),
            float(data["b"]),
            data["operation"]
        )
        return jsonify({"result": result})

    except (ValueError, KeyError, TypeError) as e:
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)