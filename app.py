from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
from dataset import top_3_crops

app = Flask(__name__)
CORS(app)

model = joblib.load("model.pkl")

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    results = top_3_crops(
        model,
        data['N'], data['P'], data['K'],
        data['temperature'], data['humidity'],
        data['ph'], data['rainfall']
    )
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
