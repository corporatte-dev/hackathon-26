from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
from dataset import recommend_with_pests

app = Flask(__name__)
CORS(app)

model = joblib.load("model.pkl")

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    raw = recommend_with_pests(
        model,
        data['N'], data['P'], data['K'],
        data['temperature'], data['humidity'],
        data['ph'], data['rainfall']
    )
    results = []
    for entry in raw:
        pests = []
        for _, row in entry['pests'].iterrows():
            pests.append({
                'name': row['pest_name'],
                'severity': row.get('severity', 'low')
            })
        results.append({
            'rank': entry['rank'],
            'name': entry['crop'],
            'confidence': round(entry['confidence'] * 100, 1),
            'pests': pests
        })
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
