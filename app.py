from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

@app.route('/join', methods=['GET'])
def join_api():
    try:
        # Get all parameters from query string
        tc = request.args.get('tc')
        uid1 = request.args.get('uid1')
        uid2 = request.args.get('uid2')
        uid3 = request.args.get('uid3')
        uid4 = request.args.get('uid4')
        uid5 = request.args.get('uid5')
        uid6 = request.args.get('uid6')
        emote_id = request.args.get('emote_id')
        key = request.args.get('key')  # key at the last position
        
        # Check if key is provided
        if not key:
            return jsonify({'error': 'key parameter is required. Use key=Ind or key=bd'}), 400
        
        # Check required parameters (tc, uid1, emote_id are required)
        if not tc:
            return jsonify({'error': 'tc parameter is required'}), 400
        if not uid1:
            return jsonify({'error': 'uid1 parameter is required'}), 400
        if not emote_id:
            return jsonify({'error': 'emote_id parameter is required'}), 400
        
        # Select target URL based on key
        if key == 'Ind':
            base_url = "http://fi10.bot-hosting.net:21505/join"
        elif key == 'bd':
            base_url = "https://mafuuuu-emote-api.onrender.com/join"
        else:
            return jsonify({'error': 'Invalid key. Use key=Ind or key=bd'}), 400
        
        # Build the target URL with parameters
        params = {
            'tc': tc,
            'uid1': uid1,
            'emote_id': emote_id
        }
        
        # Add optional uid2 to uid6 only if they exist
        if uid2:
            params['uid2'] = uid2
        if uid3:
            params['uid3'] = uid3
        if uid4:
            params['uid4'] = uid4
        if uid5:
            params['uid5'] = uid5
        if uid6:
            params['uid6'] = uid6
        
        # Make request to the target API
        response = requests.get(base_url, params=params, timeout=30)
        
        # Return the same response
        try:
            response_data = response.json()
            return jsonify(response_data), response.status_code
        except:
            # If response is not JSON, return as text
            return response.text, response.status_code, {'Content-Type': 'text/plain'}
            
    except requests.exceptions.Timeout:
        return jsonify({'error': 'Request timeout'}), 504
    except requests.exceptions.ConnectionError:
        return jsonify({'error': 'Connection error'}), 502
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/', methods=['GET'])
def home():
    return jsonify({
        'message': 'API Converter is running',
        'usage': '/join?tc=value&uid1=value&emote_id=value&uid2=value(optional)&key=Ind',
        'parameters': {
            'tc': 'Required',
            'uid1': 'Required',
            'uid2-uid6': 'Optional',
            'emote_id': 'Required',
            'key': 'Required. Use "Ind" or "bd" (must be at the end)'
        }
    }), 200

# For local development
if __name__ == '__main__':
    app.run(debug=True, port=3000)