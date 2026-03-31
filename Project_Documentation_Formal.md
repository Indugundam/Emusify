# EMUSIFY: EMOTION-BASED MUSIC AND VIDEO RECOMMENDATION SYSTEM

## TITLE PAGE

A project report on **Emusify: Emotion-Based Music and Video Recommendation System**

Submitted in partial fulfillment of the requirements for the award of the degree of

**Bachelor of Technology**

**INFORMATION TECHNOLOGY**

**By**

- Gautham Kuckian
- Prajjwal Vishwakarma
- Dipanshu Vartak

Under the esteemed guidance of **[Guide Name]**

Department of Information Technology
**[Institute/College Name]**
**[City, State]**
**[Academic Year]**

---

## CERTIFICATE

This is to certify that the project entitled **“Emusify: Emotion-Based Music and Video Recommendation System”** is a bonafide record of the project work carried out by the above students in partial fulfillment of the requirements for the award of the degree of **Bachelor of Technology** in **Information Technology** during the academic year **[Academic Year]**.

**Project Guide:** [Guide Name]

**Head of Department:** [HOD Name]

**External Examiner:** [External Examiner Name]

---

## DECLARATION

We hereby declare that the project entitled **“Emusify: Emotion-Based Music and Video Recommendation System”** is an original work carried out by us and has not been submitted to any other university or institution for the award of any degree or diploma.

**Place:** [Place]

**Date:** [Date]

**Signatures:**

- Gautham Kuckian
- Prajjwal Vishwakarma
- Dipanshu Vartak

---

## ACKNOWLEDGEMENT

We express our sincere gratitude to **[Institute/College Name]** for providing the facilities and support required to complete this project. We are grateful to our Project Guide **[Guide Name]** for valuable guidance and encouragement throughout the development process. We also thank the Head of the Department **[HOD Name]**, our faculty members, and classmates for their support and helpful feedback.

---

## ABSTRACT

Emusify is a web-based application that detects a user’s facial emotion in real time and recommends personalized music or video content accordingly. The system integrates OpenCV face detection with a deep learning model to classify emotions such as **Angry, Fear, Happy, Neutral, Sad,** and **Surprise**. Based on the detected emotion and chosen language, Emusify fetches curated playlists from **Spotify** or **YouTube**, presenting media instantly in a user-friendly interface. The application includes secure user authentication, emotion history tracking with calendar and charts, and a favorites list for saved items. Emusify demonstrates an end-to-end pipeline that combines affective computing, API integrations, and a modern web UI to deliver mood-aligned entertainment.

---

## INDEX

1. INTRODUCTION
   1.1 Objective
   1.2 About the Project
   1.3 Scope
   1.4 Purpose
2. REQUIREMENT SPECIFICATION
   2.1 Functional Requirements
   2.2 Non-Functional Requirements
   2.3 Software Requirements
   2.3.1 Operating System
   2.3.2 SDK / Libraries
   2.4 Hardware Requirements
3. ANALYSIS
   3.1 Existing System
   3.2 Proposed System
4. SOFTWARE DESCRIPTION
5. PROJECT DESCRIPTION
   5.1 Project Definition
   5.2 Module Description
6. SYSTEM DESIGN
   6.1 UML Building Blocks
   6.2 UML Diagrams
   6.2.1 Class Diagram
   6.2.2 Sequence Diagram
   6.2.3 Activity Diagram
7. DEVELOPMENT
   7.1 Sample Code
   7.2 Output
8. CONCLUSION & FUTURE SCOPE
   8.1 Conclusion
   8.2 Future Scope
9. REFERENCES

---

# 1. INTRODUCTION

Emusify addresses the need for personalized entertainment by combining real-time emotion detection with music and video recommendations. Unlike conventional recommendation systems that rely only on past behavior, Emusify uses the user’s current facial expression to drive instant suggestions, creating an engaging and adaptive experience.

## 1.1 OBJECTIVE

The objective of the project is to build a complete end-to-end system that:

- Detects facial emotions accurately using a trained deep learning model.
- Recommends music or video playlists tailored to the detected emotion and selected language.
- Provides a secure, user-friendly web interface with authentication, history, and favorites.

## 1.2 ABOUT THE PROJECT

Emusify is a Flask-based web application that connects a webcam feed to an emotion recognition model and uses third-party APIs (Spotify and YouTube) to deliver curated content. The system supports user accounts, tracks emotion history by date, and enables users to save favorite items.

## 1.3 SCOPE

The project scope includes:

- Real-time face detection and emotion classification.
- Playlist-based content recommendation for music and video.
- Multi-language playlist mapping for music (and extendable for videos).
- User authentication, session handling, and data storage via SQLite.
- History visualization and favorites management.

The scope excludes advanced personalization such as individualized recommendation modeling or real-time reinforcement learning.

## 1.4 PURPOSE

The purpose of Emusify is to demonstrate how emotion recognition can be used to deliver immediate, mood-aligned content, offering a practical and engaging application of AI in everyday entertainment.

---

# 2. REQUIREMENT SPECIFICATION

## 2.1 FUNCTIONAL REQUIREMENTS

- User registration and login system with hashed passwords.
- Real-time webcam capture and face detection.
- Emotion classification using a trained model (`fer.h5`).
- Music recommendations via Spotify playlist data.
- Video recommendations via YouTube playlist data.
- Language selection for playlist mapping.
- Emotion history tracking with calendar and chart visualization.
- Favorites (wishlist) management for music and video items.
- Spotify OAuth callback handling and token refresh utility.

## 2.2 NON-FUNCTIONAL REQUIREMENTS

- Responsive user interface for desktop and mobile browsers.
- Low-latency emotion detection (near real-time).
- Secure handling of user credentials with hashing.
- Reliable API communication with error handling.
- Scalability for moderate concurrent usage on a single host.

## 2.3 SOFTWARE REQUIREMENTS

- Python 3.x
- Flask
- OpenCV
- TensorFlow / Keras
- SQLAlchemy
- Requests
- Spotify Web API access
- YouTube Data API v3

### 2.3.1 OPERATING SYSTEM

- Windows 10/11, macOS, or Linux (tested on Windows).

### 2.3.2 SDK / LIBRARIES

- OpenCV for face detection
- TensorFlow/Keras for emotion classification
- Flask + Jinja2 for web server and templates
- SQLAlchemy for database operations
- Chart.js for emotion distribution visualization

## 2.4 HARDWARE REQUIREMENTS

- Minimum 4 GB RAM (8 GB recommended)
- Webcam required for live emotion detection
- Optional GPU for faster model inference
- Stable internet connection for API calls

---

# 3. ANALYSIS

## 3.1 EXISTING SYSTEM

Traditional music/video recommendation systems are typically based on user preferences, history, or collaborative filtering. They rarely incorporate real-time emotional context and usually require manual search or browsing.

## 3.2 PROPOSED SYSTEM

Emusify introduces emotion-aware recommendations. By automatically detecting the user’s mood through facial expressions, the system provides immediate content suggestions without requiring manual search, improving engagement and personalization. It also adds user accounts, mood history, and favorites to enhance usability.

---

# 4. SOFTWARE DESCRIPTION

- **Flask**: Handles routing, templating, and session management.
- **OpenCV**: Captures webcam frames and detects faces using Haar cascades.
- **TensorFlow/Keras**: Loads the `fer.h5` model to classify emotions.
- **Spotify API**: Retrieves tracks from curated emotion-specific playlists.
- **YouTube API**: Retrieves video items from curated emotion-specific playlists.
- **SQLAlchemy**: Manages user accounts, emotion history, and favorites in SQLite.
- **Chart.js**: Displays emotion distribution in the history dashboard.

---

# 5. PROJECT DESCRIPTION

## 5.1 PROJECT DEFINITION

Emusify integrates three core workflows: emotion detection, playlist selection, and content display. The system continuously analyzes webcam frames, determines the dominant emotion, and fetches matching playlists for music or video recommendations. Users can log in, view mood history, and save favorites.

## 5.2 MODULE DESCRIPTION

- **Authentication Module**
  - Routes: `/login`, `/logout`
  - Handles signup, login, sessions, and password hashing.

- **Emotion Detection Module**
  - Route: `/video`
  - Uses OpenCV to capture frames and Haar cascades to detect faces.
  - Loads `fer.h5` and predicts emotions from 48x48 grayscale face crops.
  - Latest emotion exposed via `/current_emotion` API.

- **Recommendation Module**
  - Route: `/result`
  - Uses selected content type (music/video) and language.
  - Resolves playlist IDs from `secret.py`.
  - Fetches playlists from Spotify/YouTube APIs.

- **History Module**
  - Routes: `/history`, `/history_data`, `/clear_history`
  - Stores detected emotions per day in SQLite.
  - Renders a calendar and distribution chart.

- **Favorites Module**
  - Routes: `/favorites`, `/add_to_wishlist`, `/remove_from_wishlist`
  - Stores and displays saved music/video items.

- **Spotify OAuth + Token Refresh**
  - Route: `/callback` stores refresh token and user ID in `secret.py`.
  - `refresh.py` uses refresh token to get new access tokens.

---

# 6. SYSTEM DESIGN

## 6.1 UML BUILDING BLOCKS

- **Classes/Models**: `User`, `EmotionHistory`, `Favorite`
- **Components**: Flask routes, emotion classifier, API clients
- **Relationships**: One-to-many between User and EmotionHistory, User and Favorite

## 6.2 UML DIAGRAMS

### 6.2.1 CLASS DIAGRAM

Entities include `User`, `EmotionHistory`, and `Favorite` with relationships defined via foreign keys in SQLite.

### 6.2.2 SEQUENCE DIAGRAM

User logs in ? opens detection page ? webcam feed starts ? emotion predicted ? user selects music/video ? playlist IDs resolved ? API call ? results rendered ? history/favorites updated.

### 6.2.3 ACTIVITY DIAGRAM

Login ? Emotion detection ? Choose music/video ? Fetch playlist ? Display results ? Save history/favorites.

---

# 7. DEVELOPMENT

## 7.1 SAMPLE CODE

```python
@app.route('/result', methods=['POST', 'GET'])
def playlistmanager():
    option = request.form['btnradio']
    language = (request.form.get('language') or 'english').strip().lower()
    emotion = current_emotion
    # Resolve playlist ID based on option + language + emotion
    # Fetch items from YouTube or Spotify
    # Render results template
```

(See `app.py` for the full implementation.)

## 7.2 OUTPUT

The system provides:

- Live camera feed with detected emotion label.
- Auto-submit after stable emotion detection.
- Music results page with Spotify embeds and wishlist controls.
- Video results page with YouTube embeds.
- Calendar-based emotion history with charts.
- Favorites list grouped by emotion and media type.

---

# 8. CONCLUSION & FUTURE SCOPE

## 8.1 CONCLUSION

Emusify successfully demonstrates a real-time emotion detection pipeline integrated with music and video recommendation services. The project highlights the practical use of AI and APIs to build a personalized, responsive web application with user accounts, mood history, and favorites.

## 8.2 FUTURE SCOPE

- Improve emotion accuracy with newer models and larger datasets.
- Add personalized recommendations beyond static playlists.
- Complete multi-language playlist IDs for YouTube.
- Add privacy controls and secure secrets management.
- Deploy to cloud platforms for wider accessibility.

---

# 9. REFERENCES

- Flask Documentation
- OpenCV Documentation
- TensorFlow/Keras Documentation
- Spotify Web API Documentation
- YouTube Data API Documentation

---

*Generated on 2026-03-18*
