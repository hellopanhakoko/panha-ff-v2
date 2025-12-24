from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route('/nickname/ff', methods=['GET'])
def get_nickname():
    # Get the 'id' parameter from the query string
    player_id = request.args.get('id')
    if not player_id:
        return jsonify({"success": False, "error": "Missing 'id' parameter"}), 400
    
    # Fetch from the real API
    real_api_url = f"https://api.isan.eu.org/nickname/ff?id={player_id}"
    try:
        response = requests.get(real_api_url)
        response.raise_for_status()  # Raise error for bad status codes
        data = response.json()
        
        # Check if the real API succeeded
        if data.get("success"):
            # Change "name" to "nickname"
            if "name" in data:
                data["nickname"] = data.pop("name")
            return jsonify(data)
        else:
            return jsonify(data)  # Return as-is if not successful
    except requests.RequestException as e:
        return jsonify({"success": False, "error": f"Failed to fetch from real API: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(debug=True)  # For local testing; remove debug=True for production
