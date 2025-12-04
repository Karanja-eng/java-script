from flask import Flask, request, jsonify
from flask_cors import CORS
from beam_calculation import calculate_loads, classify_structural_elements, calculate_beam_load, moment_distribution

app = Flask(__name__)
CORS(app, resources={r"/calculate-*": {"origins": "http://localhost:3000"}})

@app.route('/calculate-loads', methods=['POST'])
def calculate_loads_route():
    data = request.get_json()
    try:
        results = calculate_loads(data['gridConfig'], data['buildingType'])
        classification = classify_structural_elements(data['gridConfig'])
        return jsonify({**results, **classification})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/calculate-beam-load', methods=['POST'])
def calculate_beam_load_route():
    data = request.get_json()
    try:
        beam_result = calculate_beam_load(data['gridConfig'], data['beamType'], data['beamIndex'])
        return jsonify(beam_result)
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/moment-distribution', methods=['POST'])
def moment_distribution_route():
    data = request.get_json()
    try:
        md_result = moment_distribution(data['gridConfig'], data['beamType'], data['beamIndex'], data['loadData'])
        return jsonify(md_result)
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)