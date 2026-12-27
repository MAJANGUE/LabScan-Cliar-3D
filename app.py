from flask import Flask, jsonify, render_template
from pathlib import Path
import json

app = Flask(__name__)
DATA = json.loads((Path(__file__).parent / 'taxonomy.json').read_text(encoding='utf-8'))

@app.get('/')
def home():
    return render_template('index.html')

@app.get('/api/taxa')
def taxa():
    return jsonify(DATA)

@app.get('/api/health')
def health():
    return jsonify({'status': 'ok', 'version': '2.0.0', 'classification_model': 'not_trained'})

if __name__ == '__main__':
    app.run(debug=True)
