import re
from flask import Flask, render_template, request, jsonify
app = Flask(__name__)

@app.route('/')
def top():
    return render_template('index.html', **vars())

@app.route('/vote', methods=['POST'])
def answer():
    return render_template('vote.html', **vars())

@app.route('/api/v1/votes')
def vote_api():
    return jsonify({'kinoko': kinoko_count, 'takenoko':takenoko_count})

if __name__ == '__main__':
    app.run(debug=True)
