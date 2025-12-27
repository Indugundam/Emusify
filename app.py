from asyncio.windows_events import NULL
from datetime import datetime, timedelta
from shutil import register_unpack_format
from flask import Flask,render_template,request,Response,redirect,url_for,flash,session
import cv2
import requests
import os,sys
from refresh import Refresh
from contextlib import redirect_stderr, redirect_stdout
import re
import base64
from urllib.request import urlopen
import numpy as np
import time
import webbrowser
import secret
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

app=Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key_here'  # Change this to a random secret key
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

app.jinja_env.filters['emotion_to_emoji'] = lambda emotion: {
    'Happy': '😊',
    'Sad': '😢',
    'Angry': '😠',
    'Neutral': '😐',
    'Surprise': '😲',
    'Fear': '😨'
}.get(emotion, '❓')

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(150), nullable=False)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class EmotionHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    emotion = db.Column(db.String(50), nullable=False)
    date = db.Column(db.Date, nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

class Favorite(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    type = db.Column(db.String(10), nullable=False)  # 'video' or 'music'
    item_id = db.Column(db.String(100), nullable=False)
    emotion = db.Column(db.String(50), nullable=False)
    date_added = db.Column(db.DateTime, default=datetime.utcnow)

base_dir = os.path.dirname(os.path.abspath(__file__))
face_classifier = cv2.CascadeClassifier(os.path.join(base_dir, 'haarcascade_frontalface_default.xml'))
if face_classifier.empty():
    print("Error: Face classifier not loaded.")
else:
    print("Face classifier loaded successfully.")
classifier = None
emotion_labels = ['Angry','Fear','Happy','Neutral', 'Sad', 'Surprise']
current_emotion = "Neutral"

def generate_frames():
    global classifier, current_emotion
    camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    if not camera.isOpened():
        camera = cv2.VideoCapture(1, cv2.CAP_DSHOW)
        if not camera.isOpened():
            print("Error: No camera available.")
            return
    try:
        if classifier is None:
            from tensorflow.keras.models import load_model # type: ignore
            from tensorflow.keras.preprocessing.image import img_to_array # type: ignore
            classifier = load_model(os.path.join(base_dir, 'fer.h5'))
            print("Model loaded successfully")
        while True:
            success, frame = camera.read()
            if success:
                frame = cv2.flip(frame, 1)
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                faces = face_classifier.detectMultiScale(gray, scaleFactor=1.2, minNeighbors=3, minSize=(20, 20), flags=cv2.CASCADE_SCALE_IMAGE)
                print(f"Faces detected: {len(faces)}")
                for (x, y, w, h) in faces:
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 255), 2)
                    roi_gray = gray[y:y + h, x:x + w]
                    roi_gray = cv2.resize(roi_gray, (48, 48), interpolation=cv2.INTER_AREA)

                    if np.sum([roi_gray]) != 0:
                        roi = roi_gray.astype('float') / 255.0
                        roi = img_to_array(roi)
                        roi = np.expand_dims(roi, axis=0)
                        prediction = classifier.predict(roi)[0]
                        emotion = emotion_labels[prediction.argmax()]
                        current_emotion = emotion
                        label_position = (x, y)
                        cv2.putText(frame, emotion, label_position, cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                        print(emotion)
            else:
                frame = np.zeros((480, 640, 3), dtype=np.uint8)
                cv2.putText(frame, "Camera not available", (50, 240), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
            
            ret, buffer = cv2.imencode('.jpg', frame)
            frame = buffer.tobytes()
            yield (b'--frame\r\n' b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n\r\n')
    finally:
        camera.release()


@app.route('/')
def main():
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    user = User.query.get(session['user_id'])
    return render_template('main.html', username=user.username)

@app.route('/index')
def index():
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    user = User.query.get(session['user_id'])
    return render_template('index.html', username=user.username)

@app.route('/login', methods=['GET', 'POST'])
def login_page():
    if request.method == 'POST':
        if 'signup' in request.form:
            # Signup
            username = request.form['username']
            email = request.form['email']
            password = request.form['password']
            if User.query.filter_by(username=username).first() or User.query.filter_by(email=email).first():
                flash('Username or email already exists.')
                return redirect(url_for('login_page'))
            user = User(username=username, email=email)
            user.set_password(password)
            db.session.add(user)
            db.session.commit()
            flash('Account created successfully. Please log in.')
            return redirect(url_for('login_page'))
        else:
            # Login
            username = request.form['username']
            password = request.form['password']
            user = User.query.filter_by(username=username).first()
            if user and user.check_password(password):
                session['user_id'] = user.id
                return redirect(url_for('main'))
            flash('Invalid username or password.')
            return redirect(url_for('login_page'))
    return render_template('login.html')

@app.route('/spotify_login')
def spotify_login():
    auth_url = "https://accounts.spotify.com/authorize"
    params = {
        "client_id": secret.SPOTIFY_CLIENT_ID,
        "response_type": "code",
        "redirect_uri": secret.SPOTIFY_REDIRECT_URI,
        "scope": "playlist-read-private playlist-read-collaborative"
    }
    url = requests.Request('GET', auth_url, params=params).prepare().url
    return redirect(url)

@app.route('/logout')
def logout():
    session.pop('user_id', None)
    cv2.destroyAllWindows()
    return redirect(url_for('login_page'))

@app.route('/history')
def history():
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    user = User.query.get(session['user_id'])
    # Get current month
    now = datetime.now()
    year = now.year
    month = now.month
    # Get emotion data for the month
    start_date = datetime(year, month, 1).date()
    end_date = (start_date + timedelta(days=31)).replace(day=1) - timedelta(days=1)
    emotions = EmotionHistory.query.filter(
        EmotionHistory.user_id == session['user_id'],
        EmotionHistory.date >= start_date,
        EmotionHistory.date <= end_date
    ).all()
    emotion_dict = {e.date.day: e.emotion for e in emotions}
    # Generate calendar
    import calendar
    cal = calendar.monthcalendar(year, month)
    return render_template('history.html', username=user.username, cal=cal, emotion_dict=emotion_dict, month_name=calendar.month_name[month], year=year)

@app.route('/favorites')
def favorites():
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    user = User.query.get(session['user_id'])
    favs = Favorite.query.filter_by(user_id=session['user_id']).all()
    return render_template('favorites.html', username=user.username, favorites=favs)

@app.route('/video')
def video():
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    print("Video route called")
    return Response(generate_frames(),mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/callback')
def callback():
    code = request.args.get('code')
    if code:
        token_url = "https://accounts.spotify.com/api/token"
        data = {
            "grant_type": "authorization_code",
            "code": code,
            "redirect_uri": secret.SPOTIFY_REDIRECT_URI
        }
        credentials = base64.b64encode(f"{secret.SPOTIFY_CLIENT_ID}:{secret.SPOTIFY_CLIENT_SECRET}".encode()).decode()
        headers = {"Authorization": f"Basic {credentials}"}
        response = requests.post(token_url, data=data, headers=headers)
        tokens = response.json()
        if "refresh_token" in tokens:
            refresh_token = tokens["refresh_token"]
            access_token = tokens["access_token"]
            base_64 = credentials
            # Get user ID
            user_response = requests.get("https://api.spotify.com/v1/me", headers={"Authorization": f"Bearer {access_token}"})
            user_data = user_response.json()
            if "id" in user_data:
                user_id = user_data["id"]
                # Save to secret.py
                with open('secret.py', 'r') as f:
                    content = f.read()
                content = content.replace('refresh_token = "your_spotify_refresh_token_here"', f'refresh_token = "{refresh_token}"')
                content = content.replace('base_64 = "your_base64_encoded_client_id_client_secret_here"', f'base_64 = "{base_64}"')
                content = content.replace('user_id = "your_spotify_user_id_here"', f'user_id = "{user_id}"')
                with open('secret.py', 'w') as f:
                    f.write(content)
                return redirect(url_for('index'))
    return "Authorization failed."

######### Code for displaying Videos or Music ##################
@app.route('/result',methods = ["POST", "GET"])

def playlistmanager():
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    if request.method != 'POST' or 'btnradio' not in request.form:
        return Response("Invalid request")
    option = request.form['btnradio']
    print("option is "+option)
    input = current_emotion
    print(input)
    # Save emotion to history
    today = datetime.today().date()
    existing = EmotionHistory.query.filter_by(user_id=session['user_id'], date=today).first()
    if existing:
        existing.emotion = input
        existing.timestamp = datetime.utcnow()
    else:
        new_entry = EmotionHistory(user_id=session['user_id'], emotion=input, date=today)
        db.session.add(new_entry)
    db.session.commit()
    ###playlist selection###
    if input=='Happy':
        if option=="video":
            playlist_id=secret.happy
        else:
            playlist_id=secret.mhappy
        
    elif input=='Sad':
        if option=="video":
            playlist_id=secret.sad
        else:
            playlist_id=secret.msad
    elif input=='Neutral':
        if option=="video":
            playlist_id=secret.neutral
        else:
            playlist_id=secret.mneutral
    elif input=='Angry':
        if option=="video":
            playlist_id=secret.angry
        else:
            playlist_id=secret.mangry
    elif input=='Surprise':
        if option=="video":
            playlist_id=secret.surprise
        else:
            playlist_id=secret.msurprise
    elif input=='Fear':
        if option=="video":
            playlist_id=secret.fear
        else:            
            playlist_id=secret.mfear
    else:
        return Response("Enter valid keyword")

    if option == "video":
        ######### Youtube Code ###########
        search_url = 'https://www.googleapis.com/youtube/v3/playlistItems'
        search_params = {
            'key': secret.youtube_key,
            # 'q':input + 'short movie',
            'playlistId': playlist_id,
            'part': 'contentDetails',
            'maxResults': 10,
        }

        r = requests.get(search_url, params=search_params)
        if r.status_code != 200:
            return Response(f"YouTube API error: {r.status_code} - {r.text}")
        results = r.json()
        if 'items' not in results:
            return Response(f"Unexpected YouTube response: {results}")
        results = results['items']
        # print(results)
        video_ids = []
        for result in results:
            video_ids.append(result['contentDetails']['videoId'])
        # print(video_ids)

        return render_template('results.html', input=input, video_ids=video_ids)
    else:
        ########## Spotify Code ##########
        user_id = secret.user_id
        print("refreshing token")
        refreshCaller = Refresh()
        spotify_token = refreshCaller.refresh()
        print(spotify_token)
        query = "https://api.spotify.com/v1/playlists/{}/tracks".format(playlist_id)
        response = requests.get(query,
                                headers={"Content-Type": "application/json",
                                         "Authorization": "Bearer {}".format(spotify_token)})
        if response.status_code != 200:
            return Response(f"Spotify API error: {response.status_code} - {response.text}")
        response_json = response.json()
        if 'items' not in response_json:
            return Response(f"Unexpected Spotify response: {response_json}")
        response_json = response_json['items']
        # print(response_json)
        music_ids = []
        for music in response_json:
            music_ids.append(music['track']['id'])
        # print(music_ids)

        return render_template('music.html', input=input, music_ids=music_ids)
            
                                                                                 
             



    

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)