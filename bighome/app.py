from flask import Flask, jsonify
from flask_cors import CORS

from data.spots import SPOTS
from algorithms.greedy import distance_matrix, greedy_path
from algorithms.simulated_annealing import simulated_annealing

app = Flask(__name__)
CORS(app)

def path_to_coords(path):
    return [[SPOTS[i]["latitude"], SPOTS[i]["longitude"]] for i in path]


@app.route("/api/path")
def get_path():
    dist = distance_matrix(SPOTS)

    greedy = greedy_path(0, dist)
    best, length = simulated_annealing(greedy, dist)

    return jsonify({
        "length": length,
        "path": path_to_coords(best),
        "spots": SPOTS
    })


if __name__ == "__main__":
    app.run(debug=True)
