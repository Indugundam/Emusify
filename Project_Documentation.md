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

## Group Members
- Gautham Kuckian
- Prajjwal Vishwakarma
- Dipanshu Vartak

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