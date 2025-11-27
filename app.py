from flask import Flask, render_template, request, jsonify
import uuid

app = Flask(__name__)

# Placeholder for appliance data (in-memory storage for simplicity)
appliances = []

@app.route('/')
def index():
    return render_template('index.html', appliances=appliances)

@app.route('/add_appliance', methods=['POST'])
def add_appliance():
    name = request.form.get('name')
    power = request.form.get('power')
    hours = request.form.get('hours')
    appliance_id = str(uuid.uuid4())
    appliances.append({
        'id': appliance_id,
        'name': name,
        'power': power,
        'hours': hours
    })
    return jsonify({'id': appliance_id, 'name': name, 'power': power, 'hours': hours})

@app.route('/submit_feedback', methods=['POST'])
def submit_feedback():
    feedback = request.form.get('feedback')
    # Placeholder for storing feedback (e.g., save to database)
    print(feedback)
    return jsonify({'message': 'Feedback submitted successfully!'})

if __name__ == '__main__':
    app.run(debug=True)