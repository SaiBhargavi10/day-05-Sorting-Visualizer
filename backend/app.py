from flask import Flask, jsonify, request
from flask_cors import CORS
from sorting import bubble_sort, selection_sort

app = Flask(__name__)
CORS(app)  # IMPORTANT for browser access

@app.route("/sort", methods=["POST"])
def sort():
    data = request.json
    array = data["array"]
    algorithm = data["algorithm"]

    steps = []

    if algorithm == "bubble":
        generator = bubble_sort(array)
    else:
        generator = selection_sort(array)

    for state, active in generator:
        steps.append({
            "array": state,
            "active": active
        })

    return jsonify(steps)


if __name__ == "__main__":
    app.run(debug=True)
