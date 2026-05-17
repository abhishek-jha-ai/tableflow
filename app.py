from flask import Flask, jsonify, request
from datetime import datetime

app = Flask(__name__)

# In-memory storage for reservations
reservations = []

# Maximum allowed reservations per time slot
MAX_RESERVATIONS_PER_SLOT = 10

@app.route('/')
def index():
    return jsonify({"message": "Welcome to TableFlow API"})

@app.route('/reserve', methods=['POST'])
def reserve():
    data = request.get_json()
    party_size = data.get('party_size')
    datetime_str = data.get('datetime')

    # Validate inputs
    if not party_size or not isinstance(party_size, int) or party_size <= 0:
        return jsonify({'error': 'Invalid party size'}), 400
    if not datetime_str:
        return jsonify({'error': 'Missing datetime'}), 400

    try:
        reservation_time = datetime.fromisoformat(datetime_str)
    except ValueError:
        return jsonify({'error': 'Invalid datetime format. Use ISO format.'}), 400

    # Count existing reservations for the requested time slot
    count_for_slot = sum(r['party_size'] for r in reservations if r['datetime'] == datetime_str)

    if count_for_slot + party_size > MAX_RESERVATIONS_PER_SLOT:
        return jsonify({'error': 'Reservation limit exceeded for this time slot'}), 409

    # Add reservation
    reservations.append({'party_size': party_size, 'datetime': datetime_str})

    return jsonify({'message': 'Reservation successful', 'party_size': party_size, 'datetime': datetime_str}), 201

if __name__ == '__main__':
    app.run(debug=True)
