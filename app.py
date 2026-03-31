from asyncio.windows_events import NULL
from datetime import datetime, timedelta
from shutil import register_unpack_format
from flask import Flask,render_template,request,Response,redirect,url_for,flash,session, jsonify
import calendar
import cv2
import requests
import os,sys
import atexit

from streamlit import success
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
    print('fghj')
else:
    print("Face classifier loaded successfully.")
classifier = None
emotion_labels = ['Angry','Fear','Happy','Neutral', 'Sad', 'Surprise']
current_emotion = "Neutral"

# ================= CAMERA & MODEL SETUP =================
# Lazy load camera - only open when needed
camera = None

from tensorflow.keras.models import load_model # type: ignore
from tensorflow.keras.preprocessing.image import img_to_array # type: ignore

classifier = load_model(os.path.join(base_dir, 'fer.h5'))
print("✅ Emotion model loaded")

emotion_labels = ['Angry', 'Fear', 'Happy', 'Neutral', 'Sad', 'Surprise']
current_emotion = "Neutral"


def _get_spotify_app_token() -> str:
    """
    Get a Spotify access token using Client Credentials flow.
    Used as a fallback for reading public playlists if user-token access fails.
    """
    token_url = "https://accounts.spotify.com/api/token"
    try:
        auth_header = base64.b64encode(
            f"{secret.SPOTIFY_CLIENT_ID}:{secret.SPOTIFY_CLIENT_SECRET}".encode()
        ).decode()
        resp = requests.post(
            token_url,
            data={"grant_type": "client_credentials"},
            headers={"Authorization": f"Basic {auth_header}"},
            timeout=10,
        )
        if resp.status_code != 200:
            print(f"Spotify client-credentials auth error: {resp.status_code} - {resp.text}")
            return ""
        data = resp.json()
        return data.get("access_token", "") or ""
    except Exception as e:
        print(f"Error getting Spotify app token: {e}")
        return ""


@app.route('/favicon.ico')
def favicon():
    """Serve a favicon so the browser doesn't hit a 404 on /favicon.ico."""
    return redirect(url_for('static', filename='logo2.png'))

def init_camera():
    global camera
    if camera is None:
        try:
            camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
            if not camera.isOpened():
                camera = cv2.VideoCapture(1, cv2.CAP_DSHOW)
            if not camera.isOpened():
                print("⚠️ Warning: Could not open webcam")
                return False
            print("✅ Webcam opened successfully")
            return True
        except Exception as e:
            print(f"Error opening webcam: {e}")
            return False
    return True

def release_camera():
    global camera
    try:
        if camera is not None and camera.isOpened():
            camera.release()
    finally:
        camera = None

def generate_frames():
    global current_emotion
    import time
    stable_emotion = None
    stable_start_time = None
    last_emotion = None
    stability_duration = 20  # seconds
    emotion_counts = {label: 0 for label in emotion_labels}
    try:
        while True:
            if camera is None:
                break
            success, frame = camera.read()
            if not success:
                frame = np.zeros((480, 640, 3), dtype=np.uint8)
                cv2.putText(frame, "Camera Error", (50, 240),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
            else:
                frame = cv2.flip(frame, 1)
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                faces = face_classifier.detectMultiScale(
                    gray, scaleFactor=1.2, minNeighbors=3, minSize=(20, 20)
                )
                for (x, y, w, h) in faces:
                    roi_gray = gray[y:y+h, x:x+w]
                    roi_gray = cv2.resize(roi_gray, (48, 48))
                    roi = roi_gray.astype("float") / 255.0
                    roi = img_to_array(roi)
                    roi = np.expand_dims(roi, axis=0)
                    prediction = classifier.predict(roi, verbose=0)[0]
                    emotion = emotion_labels[prediction.argmax()]
                    current_emotion = emotion
                    emotion_counts[emotion] += 1
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (0,255,255), 2)
                    cv2.putText(frame, emotion, (x, y-10),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0,255,0), 2)
                    # Stability check
                    if last_emotion != emotion:
                        stable_start_time = time.time()
                        last_emotion = emotion
                    elif stable_start_time and (time.time() - stable_start_time >= stability_duration):
                        stable_emotion = emotion
                        # Save stable emotion to DB or history here
                        # ...existing code for DB save...
                        stable_start_time = None  # Reset after saving
            ret, buffer = cv2.imencode('.jpg', frame)
            frame = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
    except GeneratorExit:
        # Client disconnected (navigated away from detection page).
        pass
    finally:
        # Ensure webcam is released when leaving the detection page.
        release_camera()


@app.route('/')
def main():
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    release_camera()
    user = db.session.get(User, session['user_id'])
    return render_template('main.html', username=user.username)

@app.route('/index')
def index():
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    user = db.session.get(User, session['user_id'])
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
            flash('Account created successfully. Please log in.','success')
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
    release_camera()
    return redirect(url_for('login_page'))

@app.route('/history')
def history():
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    release_camera()
    user = db.session.get(User, session['user_id'])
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


@app.route('/clear_history', methods=['POST'])
def clear_history():
    """Clear all emotion history for the current user."""
    if 'user_id' not in session:
        return {'success': False, 'message': 'Not logged in'}, 401
    
    try:
        EmotionHistory.query.filter_by(user_id=session['user_id']).delete()
        db.session.commit()
        return {'success': True, 'message': 'History cleared'}
    except Exception as e:
        db.session.rollback()
        return {'success': False, 'message': str(e)}, 500


@app.route('/history_data')
def history_data():
    """Return calendar matrix and emotion mapping for a given month/year for the current user."""
    if 'user_id' not in session:
        return {'success': False, 'message': 'Not logged in'}, 401

    # parse query params
    try:
        month = int(request.args.get('month', datetime.now().month))
        year = int(request.args.get('year', datetime.now().year))
    except ValueError:
        return {'success': False, 'message': 'Invalid month or year'}, 400

    # build calendar matrix
    cal = calendar.monthcalendar(year, month)

    # fetch emotions for this user & month
    start_date = datetime(year, month, 1).date()
    end_date = (start_date + timedelta(days=31)).replace(day=1) - timedelta(days=1)
    emotions = EmotionHistory.query.filter(
        EmotionHistory.user_id == session['user_id'],
        EmotionHistory.date >= start_date,
        EmotionHistory.date <= end_date
    ).all()

    # build mapping day -> most recent emotion (for quick emoji display)
    emotion_dict = {}
    # build mapping day -> counts per emotion
    day_counts = {}
    for e in emotions:
        d = e.date.day
        emotion_dict[d] = e.emotion  # last one wins for quick icon
        if d not in day_counts:
            day_counts[d] = {}
        day_counts[d][e.emotion] = day_counts[d].get(e.emotion, 0) + 1

    # compute monthly distribution (total counts)
    distribution = {}
    for dcounts in day_counts.values():
        for emo, cnt in dcounts.items():
            distribution[emo] = distribution.get(emo, 0) + cnt

    return {
        'success': True,
        'cal': cal,
        'month_name': calendar.month_name[month],
        'year': year,
        'emotion_dict': emotion_dict,
        'day_counts': day_counts,
        'distribution': distribution
    }

@app.route('/add_to_wishlist', methods=['POST'])
def add_to_wishlist():
    if 'user_id' not in session:
        return {'success': False, 'message': 'Not logged in'}, 401
    
    data = request.get_json()
    item_id = data.get('item_id')
    emotion = data.get('emotion')
    item_type = data.get('type', 'music')
    
    # Check if already in wishlist
    existing = Favorite.query.filter_by(
        user_id=session['user_id'],
        item_id=item_id,
        type=item_type
    ).first()
    
    if existing:
        return {'success': False, 'message': 'Already in wishlist'}, 400
    
    # Add to wishlist
    favorite = Favorite(
        user_id=session['user_id'],
        type=item_type,
        item_id=item_id,
        emotion=emotion
    )
    db.session.add(favorite)
    db.session.commit()
    
    return {'success': True, 'message': 'Added to wishlist'}

@app.route('/remove_from_wishlist', methods=['POST'])
def remove_from_wishlist():
    if 'user_id' not in session:
        return {'success': False, 'message': 'Not logged in'}, 401
    
    data = request.get_json()
    favorite_id = data.get('favorite_id')
    
    favorite = Favorite.query.filter_by(
        id=favorite_id,
        user_id=session['user_id']
    ).first()
    
    if not favorite:
        return {'success': False, 'message': 'Favorite not found'}, 404
    
    db.session.delete(favorite)
    db.session.commit()
    
    return {'success': True, 'message': 'Removed from wishlist'}

@app.route('/favorites')
def favorites():
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    release_camera()
    user = db.session.get(User, session['user_id'])
    favs = Favorite.query.filter_by(user_id=session['user_id']).all()
    return render_template('favorites.html', username=user.username, favorites=favs)

@app.route('/video')
def video():
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    
    # Initialize camera only when this route is accessed
    if not init_camera():
        return "Error: Could not open webcam", 500

    return Response(
        generate_frames(),
        mimetype='multipart/x-mixed-replace; boundary=frame'
    )


@app.route('/current_emotion')
def current_emotion_api():
    """Lightweight API to expose the latest detected emotion for the logged-in user."""
    if 'user_id' not in session:
        return jsonify({"emotion": None}), 401
    return jsonify({"emotion": current_emotion})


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
            print("Spotify authorization successful")
            refresh_token = tokens["refresh_token"]
            access_token = tokens["access_token"]
            print("Refresh token:", refresh_token)
            print("Access token:", access_token)
            print("Base64 credentials:", credentials)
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
    language = (request.form.get('language') or 'english').strip().lower()
    print("option is "+option)
    input = current_emotion
    print(input)
    user = db.session.get(User, session['user_id'])
    username = user.username if user else ""
    # Save emotion to history (allow multiple captures per day)
    today = datetime.today().date()
    new_entry = EmotionHistory(user_id=session['user_id'], emotion=input, date=today)
    db.session.add(new_entry)
    db.session.commit()
    ###playlist selection###
    playlist_id = ""
    if option == "video":
        playlist_id = (secret.VIDEO_PLAYLIST_IDS.get(language, {}) or {}).get(input, "")
        # fallback to legacy ids if language-specific id not set yet
        if not playlist_id:
            playlist_id = {
                "Happy": getattr(secret, "happy", ""),
                "Sad": getattr(secret, "sad", ""),
                "Neutral": getattr(secret, "neutral", ""),
                "Angry": getattr(secret, "angry", ""),
                "Surprise": getattr(secret, "surprise", ""),
                "Fear": getattr(secret, "fear", ""),
            }.get(input, "")
    else:
        playlist_id = (secret.MUSIC_PLAYLIST_IDS.get(language, {}) or {}).get(input, "")
        # fallback to legacy ids if language-specific id not set yet
        if not playlist_id:
            playlist_id = {
                "Happy": getattr(secret, "mhappy", ""),
                "Sad": getattr(secret, "msad", ""),
                "Neutral": getattr(secret, "mneutral", ""),
                "Angry": getattr(secret, "mangry", ""),
                "Surprise": getattr(secret, "msurprise", ""),
                "Fear": getattr(secret, "mfear", ""),
            }.get(input, "")

    if not playlist_id:
        return Response(f"No playlist ID configured for {option} / {language} / {input}")

    if option == "video":
        ######### Youtube Code ###########
        search_url = 'https://www.googleapis.com/youtube/v3/playlistItems'
        video_ids = []
        page_token = None
        while True:
            search_params = {
                'key': secret.youtube_key,
                # 'q':input + 'short movie',
                'playlistId': playlist_id,
                'part': 'contentDetails',
                'maxResults': 50,
            }
            if page_token:
                search_params['pageToken'] = page_token

            r = requests.get(search_url, params=search_params)
            if r.status_code != 200:
                return Response(f"YouTube API error: {r.status_code} - {r.text}")
            results = r.json()
            if 'items' not in results:
                return Response(f"Unexpected YouTube response: {results}")
            for result in results['items']:
                video_ids.append(result['contentDetails']['videoId'])

            page_token = results.get('nextPageToken')
            if not page_token:
                break

        ########## Fetch User Favorites (Videos) ##########
        user_favs = Favorite.query.filter_by(
            user_id=session['user_id'],
            type='video'
        ).all()

        fav_item_ids = [f.item_id for f in user_favs]

        return render_template(
            'results.html',
            username=username,
            input=input,
            language=language,
            video_ids=video_ids,
            favorites=fav_item_ids
        )
    else:
        ########## Spotify Code ##########
        # get user's existing music favorites (used regardless of Spotify status)
######### Code for displaying Videos or Music ##################
        print("refreshing token")
        refreshCaller = Refresh()
        spotify_token = refreshCaller.refresh()
        print(spotify_token)
        print("playlist id",playlist_id)

        # ✅ Correct endpoint for playlist items
        query = f"https://api.spotify.com/v1/playlists/{playlist_id}/items"

        response = requests.get(
            query,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {spotify_token}"
            }
        )

        if response.status_code != 200:
            return Response(f"Spotify API error: {response.status_code} - {response.text}")

        response_json = response.json()

        # ✅ Check items exist
        if 'items' not in response_json:
            return Response(f"Unexpected Spotify response: {response_json}")

        tracks = response_json['items']

        ########## Extract Music IDs ##########
        music_ids = []

        for music in tracks:
            # ✅ Handle null safety
            if music.get('item') and music['item'].get('id'):
                music_ids.append(music['item']['id'])

        ########## Fetch User Favorites ##########
        user_favs = Favorite.query.filter_by(
            user_id=session['user_id'],
            type='music'
        ).all()

        fav_item_ids = [f.item_id for f in user_favs]

        ########## Render Template ##########
        return render_template(
            'music.html',
            input=input,
            music_ids=music_ids,
            favorites=fav_item_ids,
            username=username,
            language=language
        )
            
                                                                                 
# Clean up on exit
@atexit.register
def cleanup():
    global camera
    release_camera()
    cv2.destroyAllWindows()
            

if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    # Always start the app at the login page in the browser.
    try:
        webbrowser.open('http://127.0.0.1:5000/login')
    except Exception:
        # If opening the browser fails (e.g., headless), just run the server.
        pass

    app.run(debug=False, threaded=True)
