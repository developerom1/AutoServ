from flask import Flask, render_template, request, jsonify
from agent import process_query
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit_query', methods=['POST'])
def submit_query():
    data = request.json
    name = data.get('name')
    email = data.get('email')
    phone = data.get('phone')
    query_text = data.get('query')

    if not all([name, email, phone, query_text]):
        return jsonify({'error': 'Missing required fields'}), 400

    try:
        response = process_query(name, email, phone, query_text)
        return jsonify({'response': response})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
