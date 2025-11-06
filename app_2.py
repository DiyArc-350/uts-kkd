from flask import Flask, request, jsonify
from itertools import combinations

app = Flask(__name__)


@app.route('/compute-combinations', methods=['POST'])
def compute_combinations():
    try:
        data = request.get_json()
        fruits = data.get('fruits', [])

        fruit_combinations = list(combinations(fruits, 2))

        result = {
            'combinations': [list(combo) for combo in fruit_combinations],
            'total_combinations': len(fruit_combinations)
        }

        print(f"Received fruits: {fruits}")
        print(f"Generated {len(fruit_combinations)} combinations")

        return jsonify(result), 200

    except Exception as e:
        return jsonify({
            'error': str(e)
        }), 500


@app.route('/health', methods=['GET'])
def health_check():

    return jsonify({'status': 'healthy'}), 200


if __name__ == '__main__':
    print("=" * 60)
    print("App-2 (Server) - Fruit Combination API")
    print("=" * 60)
    print("Starting server on http://localhost:5000")
    print("Endpoints:")
    print("  POST /compute-combinations - Compute fruit combinations")
    print("  GET  /health - Health check")
    print("=" * 60)
    app.run(debug=True, host='0.0.0.0', port=5000)