from flask import Flask, request, jsonify
from flask_cors import CORS # Import CORS to handle cross-origin requests
import json
import os

app = Flask(__name__)
# Enable CORS for all routes and origins. This is crucial for a separate front end.
CORS(app) 

@app.route('/login', methods=['POST'])
def receive_data():
    """
    Handles POST requests to the /login endpoint.
    """
    try:
        # Get the JSON data from the request body
        data = request.json
        if not data:
            return jsonify({"message": "Invalid request: No JSON data found."}), 400

        username = data.get('username')
        password = data.get('password')

        if not username or not password:
            return jsonify({"message": "Invalid request: Username or password missing."}), 400

        # Define the path to your data file
        file_path = 'user_details.txt'

        # Store the data in a text file
        with open(file_path, 'a') as f:
            f.write(f"Username: {username}, Password: {password}\n")

        print(f"Received and stored data: Username: {username}, Password: {password}")
        return jsonify({"message": "Data received and stored successfully!"}), 200

    except Exception as e:
        print(f"An error occurred: {e}")
        return jsonify({"message": f"An internal server error occurred: {e}"}), 500

if __name__ == '__main__':
    # Use 0.0.0.0 to make the server accessible from any IP on the network.
    # debug=True allows for automatic reloading on code changes.
    app.run(host='0.0.0.0', port=5000, debug=True)