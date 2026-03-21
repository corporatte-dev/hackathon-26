from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import numpy as np

app = Flask(__name__)
CORS(app)

try:
    with open('model.pkl', 'rb') as f:
        model = pickle.load(f)
except Exception as e:
    print(f"Error: {e}")

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        features = [
            data['N'], 
            data['P'], 
            data['K'], 
            data['temperature'], 
            data['humidity'], 
            data['ph'], 
            data['rainfall']
        ]
        
        prediction = model.predict([np.array(features)])
        return jsonify({'crop': str(prediction[0])})

    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(port=5000)