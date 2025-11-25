from flask import Flask, request, jsonify, render_template, session, redirect, url_for
from flask_cors import CORS
import cv2
import numpy as np
from fer.fer import FER
import base64
import os
import sqlite3

app = Flask(__name__, static_folder='static', template_folder='templates')
app.secret_key = 'super_secret_key_for_emotune_demo' # Change this in production
CORS(app)

detector = FER(mtcnn=True)

@app.route('/')
def index():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('index.html', user=session['user'])

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Mock authentication
        if username == 'admin' and password == 'password':
            session['user'] = username
            return redirect(url_for('index'))
        else:
            return render_template('login.html', error="Invalid credentials")
            
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"}), 200

@app.route('/predict_emotion', methods=['POST'])
def predict_emotion():
    try:
        data = request.json
        if 'image' not in data:
            return jsonify({"error": "No image provided"}), 400

        # Decode base64 image
        image_data = base64.b64decode(data['image'].split(',')[1])
        nparr = np.frombuffer(image_data, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

        # Detect emotion
        emotion, score = detector.top_emotion(img)
        
        if not emotion:
            return jsonify({"emotion": "neutral", "score": 0.0}), 200

        return jsonify({"emotion": emotion, "score": score}), 200

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/recommend_music', methods=['POST'])
def recommend_music():
    data = request.json
    emotion = data.get('emotion', 'neutral')
    
    try:
        conn = sqlite3.connect('songs.db')
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        # Get songs for the emotion, fallback to neutral if empty
        cursor.execute('SELECT * FROM songs WHERE emotion = ?', (emotion,))
        rows = cursor.fetchall()
        
        if not rows:
            cursor.execute('SELECT * FROM songs WHERE emotion = ?', ('neutral',))
            rows = cursor.fetchall()
            
        songs = []
        for row in rows:
            songs.append({
                "title": row['title'],
                "artist": row['artist'],
                "genre": row['genre'],
                "audio_url": row['audio_url']
            })
            
        conn.close()
        return jsonify({"emotion": emotion, "songs": songs}), 200
        
    except Exception as e:
        print(f"Database error: {e}")
        return jsonify({"error": "Failed to fetch recommendations"}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
