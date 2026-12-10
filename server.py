from flask import Flask, request, jsonify
import util
app = Flask(__name__)

@app.route('/get_location_names')
def get_location_names():
    response = jsonify({
        'locations': util.get_location_names()
    })
    response.headers.add('Access-Control-Allow-Origin', '*')
    return response

@app.route('/predict_home_price', methods=['POST'])
def predict_home_price():
    try:
        if 'total_sqft' not in request.form or 'location' not in request.form or 'bhk' not in request.form or 'bath' not in request.form:
            return jsonify({'error': 'Missing required fields'}), 400
            
        total_sqft_str = request.form['total_sqft']
        location = request.form['location']
        bhk_str = request.form['bhk']
        bath_str = request.form['bath']
        
        if not isinstance(location, str) or not location.strip():
            return jsonify({'error': 'Invalid location'}), 400
            
        total_sqft = float(total_sqft_str)
        bhk = int(bhk_str)
        bath = int(bath_str)
        
        if total_sqft <= 0 or bhk <= 0 or bath <= 0:
            return jsonify({'error': 'Numeric values must be positive'}), 400
    except (ValueError, TypeError):
        return jsonify({'error': 'Invalid data types or malformed input'}), 400

    response = jsonify({
        'estimated_price': util.get_estimated_price(location,total_sqft,bhk,bath)
    })

    response.headers.add('Access-Control-Allow-Origin', '*')
    return response
if __name__ == "__main__":
    print("Starting Python Flask Server For Home price Prediction...")
    util.load_saved_artifacts()
    app.run()