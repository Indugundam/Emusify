# Emusify: Emotion-Based Music and Video Recommendation System

## Project Overview

**Emusify** is a web-based application that leverages computer vision and machine learning to detect user emotions via facial recognition and recommend personalized music or video content accordingly.This system aims to enhance user well-being by providing tailored entertainment based on detected moods.

### Key Features
- **Real-Time Emotion Detection**: Uses webcam input to identify emotions (Angry, Fear, Happy, Neutral, Sad, Surprise).
- **Content Recommendations**:
  - **Music**: Spotify playlists curated for each emotion.
  - **Videos**: YouTube playlists with short videos matching the mood.
- **User-Friendly Interface**: Simple web app with live video feed and embedded media players.
- **API Integrations**: Seamless connection to Spotify and YouTube APIs for content fetching.

### Technologies Used
- **Backend**: Python, Flask
- **Computer Vision & AI**: OpenCV, TensorFlow/Keras
- **APIs**: Spotify Web API, YouTube Data API v3
- **Frontend**: HTML, CSS, Bootstrap
- **Authentication**: OAuth 2.0 (Spotify)

## Project Structure

```
emusify_final/
├── emusify/
│   ├── app.py                          # Main Flask application
│   ├── fer.h5                          # Pre-trained emotion recognition model
│   ├── haarcascade_frontalface_default.xml  # OpenCV face detection cascade
│   ├── get_spotify_tokens.py           # Spotify OAuth setup script
│   ├── refresh.py                      # Token refresh utility
│   ├── requirement.txt                 # Python dependencies
│   ├── secret.py                       # API keys and configuration
│   ├── README.md                       # Project README
│   ├── __pycache__/                    # Python bytecode cache
│   ├── static/
│   │   └── main.css                    # CSS styles
│   └── templates/
│       ├── base.html                   # Base HTML template
│       ├── index.html                  # Emotion detection page
│       ├── main.html                   # Landing page
│       ├── music.html                  # Music results page
│       └── results.html                # Video results page
```

## Installation and Setup

### Prerequisites
- Python 3.x
- Webcam access
- Spotify Developer Account
- YouTube Data API Key

### Steps
1. **Clone or Download the Project**:
   - Ensure the project is in your workspace.

2. **Install Dependencies**:
   ```bash
   pip install -r requirement.txt
   ```

3. **API Setup**:
   - **Spotify**:
     - Create an app at [Spotify Developer Dashboard](https://developer.spotify.com/dashboard).
     - Obtain Client ID, Client Secret, and set Redirect URI to `http://127.0.0.1:5000/callback`.
     - Run `get_spotify_tokens.py` to authorize and obtain refresh tokens.
   - **YouTube**:
     - Enable YouTube Data API v3 in Google Cloud Console.
     - Generate an API key.
   - Update `secret.py` with your keys, tokens, and playlist IDs.

4. **Configure Playlists**:
   - Create Spotify playlists for each emotion and note their IDs.
   - Create YouTube playlists and note their IDs.
   - Update the playlist mappings in `secret.py`.

5. **Run the Application**:
   ```bash
   python app.py
   ```
   - Access at `http://127.0.0.1:5000/`.

## Execution Process (Runbook)

Use this as the quick, repeatable run sequence for Emusify.

1. **Install dependencies**: `pip install -r requirement.txt`
1. **Configure keys and playlists**: Set `SPOTIFY_CLIENT_ID`, `SPOTIFY_CLIENT_SECRET`, `SPOTIFY_REDIRECT_URI`, and `YOUTUBE_API_KEY` in `secret.py`, and ensure `VIDEO_PLAYLIST_IDS` and `MUSIC_PLAYLIST_IDS` contain IDs for each emotion and language.
1. **(Optional) Get Spotify refresh token**: Run `python get_spotify_tokens.py` and follow prompts to update `refresh_token`, `base_64`, and `user_id` in `secret.py`.
1. **Start the app**: `python app.py`. On first launch, the SQLite DB is created at `instance/users.db`, and the server opens `http://127.0.0.1:5000/login` by default.
1. **Login or sign up**: New users register on the login page, then log in.
1. **Detect emotion**: Navigate to **Get Started** (emotion detection) to enable webcam; the app streams frames from `/video` and detects emotion.
1. **Get recommendations**: Choose **Music** or **Video** and submit; the app fetches playlist items from Spotify/YouTube and renders results.

## Modules and Responsibilities

- `app.py`: Flask app initialization, routes, and session handling; SQLAlchemy models (`User`, `EmotionHistory`, `Favorite`); camera lifecycle, frame processing, and emotion inference; Spotify and YouTube integrations for recommendations.
- `refresh.py`: Spotify access token refresh using stored `refresh_token`.
- `get_spotify_tokens.py`: One-time OAuth flow to obtain Spotify `refresh_token` and `user_id`.
- `secret.py`: API keys, OAuth config, and playlist ID mappings; language/emotion playlist dictionaries used at runtime.
- `fer.h5`: Pre-trained Keras emotion recognition model.
- `haarcascade_frontalface_default.xml`: OpenCV Haar cascade for face detection.
- `templates/`: HTML views for login, main landing, detection, and results pages.
- `static/`: CSS, images, and UI assets.
- `instance/users.db`: SQLite database created on first run for users, history, favorites.

## Navigation and Routes

- `/login`:
  - Login + sign-up page. Default landing page on startup.
- `/`:
  - Main landing page after login (welcome + Get Started).
- `/index`:
  - Emotion detection page with webcam stream and language selection.
- `/video`:
  - MJPEG video feed used by the detection page.
- `/current_emotion`:
  - JSON API for the latest detected emotion.
- `/result` (POST):
  - Recommendation endpoint. Chooses Spotify or YouTube flow based on form input.
- `/history`:
  - Calendar view of detected emotions per day.
- `/history_data`:
  - JSON API for calendar data and emotion distribution.
- `/favorites`:
  - List of saved favorite tracks/videos.
- `/add_to_wishlist` and `/remove_from_wishlist`:
  - JSON APIs to manage favorites.
- `/spotify_login` and `/callback`:
  - Spotify OAuth flow endpoints.
- `/logout`:
  - Ends session, releases camera resources, redirects to login.

## Technologies Used

- Python 3
- Flask (web framework)
- SQLAlchemy + SQLite (user, history, favorites storage)
- OpenCV (webcam capture and face detection)
- TensorFlow/Keras (emotion classification model)
- NumPy (image pre-processing)
- Requests (HTTP to Spotify and YouTube APIs)
- Spotify Web API (playlist and track data)
- YouTube Data API v3 (playlist and video data)
- HTML, CSS, JavaScript (frontend)
- Bootstrap 5 (UI components)
- Font Awesome + Google Fonts (icons and typography)

## How It Works

### Workflow
1. **Landing Page**: User visits the main page and clicks "Get Started".
2. **Emotion Detection**: Webcam captures video; OpenCV detects faces, and the Keras model classifies emotions.
3. **Selection**: User chooses between Music or Video recommendations.
4. **Recommendations**:
   - **Music**: Fetches tracks from Spotify playlists via API.
   - **Video**: Fetches videos from YouTube playlists via API.
5. **Display**: Results are embedded in the web page for immediate playback.

### Technical Details
- **Emotion Detection**:
  - Uses Haar cascades for face detection.
  - Pre-trained model (`fer.h5`) predicts emotions from grayscale face images (48x48 pixels).
  - Processes frames for 5 seconds to determine the dominant emotion.
- **API Handling**:
  - Spotify: OAuth for authentication, token refresh for API calls.
  - YouTube: Direct API queries for playlist items.
- **Error Handling**: Checks for API errors and missing detections.

## Dependencies

- Flask==2.3.3
- opencv-python
- tensorflow
- numpy
- requests==2.31.0
- google-api-python-client==2.95.0
- spotipy==2.23.0
- pillow

## Screenshots

### Frontend
![Frontend](https://github.com/PrajjwalV27/Emotion-based-Music-and-Video-Recommendation-System-/assets/94838404/626964b7-98e3-4e48-a5fc-856c44c93dda)

### Face Detection
![Face Detection](https://github.com/PrajjwalV27/Emotion-based-Music-and-Video-Recommendation-System-/assets/94838404/123ddcf9-808b-41ad-aef6-6da994cc01b3)

### Video Output
![Video Output](https://github.com/PrajjwalV27/Emotion-based-Music-and-Video-Recommendation-System-/assets/94838404/e88ae0cb-51a8-4182-ba2b-2ea85ab7f556)

### Music Output
![Music Output](https://github.com/PrajjwalV27/Emotion-based-Music-and-Video-Recommendation-System-/assets/94838404/23b81bb4-bc29-4349-95cb-ae620e51d679)

## Future Improvements
- Dynamic playlist generation based on user preferences.
- Enhanced emotion detection with more advanced models.
- Cloud deployment for broader access.
- Additional features like mood history or social sharing.

## License
This project is for educational purposes. Ensure compliance with API terms of service.

---

*Generated on December 25, 2025*</content>
<parameter name="filePath">c:\Users\indug\OneDrive\Desktop\emusify_final\emusify_final\emusify\Project_Documentation.md
