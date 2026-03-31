YOUTUBE_API_KEY = "AIzaSyCDCek-NnDqXSaC2HekxHgg7AMCq8JOaqU"
SPOTIFY_CLIENT_ID = "fcb84bf0edf44981b8b2ddd092420faa"
SPOTIFY_CLIENT_SECRET = "6ad485aa12764efabac452c7c3912ffd"
SPOTIFY_REDIRECT_URI = "http://127.0.0.1:5000/callback"

# Add your Spotify refresh token and base64 encoded client_id:client_secret
refresh_token = "AQD-74GE5wjS28Z4NFvBGeWSMDIbi6kIACaagK3bQXqADCn-6PKRGZ1UHNf2HVQQz_w9VVUuaVTsbFoFmNLsReyx6nyR2PNUGHbeIGLAOi9gSGGG76g0GcvnqNuddEDfQlU"
base_64 = "ZmNiODRiZjBlZGY0NDk4MWI4YjJkZGQwOTI0MjBmYWE6NmFkNDg1YWExMjc2NGVmYWJhYzQ1MmM3YzM5MTJmZmQ="

# YouTube API key (same as YOUTUBE_API_KEY)
youtube_key = YOUTUBE_API_KEY

# Your Spotify user ID
user_id = "31lbwb6q3fbrvnbrpztx2qhpne5m"

# # Playlist IDs for videos (YouTube playlist IDs)
# happy = "PLpnFifgFg33DOWsPwZI-uMAicI3gImWUB"  # Example: Happy Videos
# sad = "PLFgquLnL59akz2LF6jQK7Lm-Hn9XKFx1"  # Example: Sad Videos
# neutral = "PLpnFifgFg33DOWsPwZI-uMAicI3gImWUB"  # Example
# angry = "PLFgquLnL59alCl_2TQvOiD5Vgm1hCaGSI"  # Example
# surprise = "PLFgquLnL59alCl_2TQvOiD5Vgm1hCaGSI"  # Example
# fear = "PLFgquLnL59alCl_2TQvOiD5Vgm1hCaGSI"  # Example

# Playlist IDs for music (Spotify playlist IDs) - Create playlists in your Spotify account and replace with their IDs
# mhappy = "2LQ6KmhFaztR9u0BdgxgP3"
# msad = "2LQ6KmhFaztR9u0BdgxgP3"
# mneutral = "2LQ6KmhFaztR9u0BdgxgP3"
# mangry = "2LQ6KmhFaztR9u0BdgxgP3"
# msurprise = "2LQ6KmhFaztR9u0BdgxgP3"
# mfear = "2LQ6KmhFaztR9u0BdgxgP3"

# ================= Language + Emotion Playlist IDs =================
# Fill these later with your real playlist IDs.
# 6 languages × 6 emotions = 36 playlist IDs per content type.
SUPPORTED_LANGUAGES = ["telugu", "hindi", "english", "malayalam", "tamil", "kannada"]
SUPPORTED_EMOTIONS = ["Angry", "Fear", "Happy", "Neutral", "Sad", "Surprise"]

# YouTube playlist IDs (for Video recommendations)
VIDEO_PLAYLIST_IDS = {
    "telugu":    {"Angry": "PLoBgqTNbMDx1d7zZhSNV6ZNk2Fc2keIyX", "Fear": "PLoBgqTNbMDx2jRr8qVc_KrIPE5K2OoHyr", "Happy": "PLoBgqTNbMDx2wxvSIR8a7i-Pi1Jg1LMDA", "Neutral": "PLoBgqTNbMDx0MrrnqWvMMB6IfkDgkyYjt", "Sad": "PLoBgqTNbMDx2ImTzK_huQCXgGpfjvd_Hz", "Surprise": "PLoBgqTNbMDx2hwTbGRjq7pmO5EjQu1UJ3"},
    "hindi":     {"Angry": "PLoBgqTNbMDx3YWPF93bho9BDEfGnVOQWs", "Fear": "PLoBgqTNbMDx1d_YgvyK69ZzGnjai1nByv", "Happy": "PLoBgqTNbMDx2TuiJB1xpqHTrBA2Vf5spj", "Neutral": "PLoBgqTNbMDx3dEPz983ymalaehnXoLgM3", "Sad": "PLoBgqTNbMDx2YUqdS6WQ8muhBf3K5rO7N", "Surprise": "PLoBgqTNbMDx1LBqrzdmTKUjaWyybfp7J8"},
    "english":   {"Angry": "PLoBgqTNbMDx0buss6XR9MKGb88YMDED5K", "Fear": "PLoBgqTNbMDx16tkBJIBvSQinAbxsglBTE", "Happy": "PLoBgqTNbMDx0yvyW9KxEYFxT8hs-RMLUi", "Neutral": "PLoBgqTNbMDx14hIpyRhEFWynJT_I09N9l", "Sad": "PLoBgqTNbMDx29D0xChswzQyk60rhdsAZ8", "Surprise": "PLoBgqTNbMDx0ctXTXNjwcaevXV4dw8FUL"},
    "malayalam": {"Angry": "PLoBgqTNbMDx2aDuKj-wWf2ecwOYgBcd2L", "Fear": "PLoBgqTNbMDx2LDRfQezeJBQY3k5zyAZ3m", "Happy": "PLoBgqTNbMDx1-s93tmaI3w4MnKuDTws0A", "Neutral": "PLoBgqTNbMDx3vIkxjbCrdDxNYouU7GfDq", "Sad": "PLoBgqTNbMDx0Nf4UlVaVsjf1k0drk2dJQ", "Surprise": "PLoBgqTNbMDx02KUdif5SleaRnMNI1DBuk"},
    "tamil":     {"Angry": "PLoBgqTNbMDx0kKXYIZapYK-xXewCyujU8", "Fear": "PLoBgqTNbMDx0iA-sUtljeSY_w-PMbLdXL", "Happy": "PLoBgqTNbMDx1xHk5gE_1QPdFP3yKAMuCo", "Neutral": "PLoBgqTNbMDx2osVDkA9HQYTmaX_AUVJbz", "Sad": "PLoBgqTNbMDx0te2lWEe-Df8FmwRQMjmAW", "Surprise": "PLoBgqTNbMDx2CvUhcnRkYkKUTFlbDZLy8"},
    "kannada":   {"Angry": "PLoBgqTNbMDx2sR0ley9unVDNm37lTltEH", "Fear": "PLoBgqTNbMDx3bczxgYoJTcbn-zZaYQfNV", "Happy": "PLoBgqTNbMDx1m3McAhhKn4x20GScB7kNM", "Neutral": "PLoBgqTNbMDx2hgaaWIUrN--p3A_5g6tTf", "Sad": "PLoBgqTNbMDx0Qi_m9P_tyu1vh-23--SeC", "Surprise": "PLoBgqTNbMDx1q9_YNKalpJyeHjOqLAc7O"},
}

# Spotify playlist IDs (for Music recommendations)
MUSIC_PLAYLIST_IDS = {
    "telugu":    {"Angry": "7EtUsgGVChlyX0izpQ2vro", "Fear": "398lfOLC4MwHu8P7l9KTl7", "Happy": "0BnagyOPA0oX8TMo0VJ4oc", "Neutral": "38DEVz2VcFaCyotKGUFegQ", "Sad": "6kRJAwOwtHlZZj3B8tdC5h", "Surprise": "3PRjd3JVncZgNP3aEw8aLk"},
    "hindi":     {"Angry": "33eMBenZiz0nCINGnTPNmQ", "Fear": "5QFPBvTYSJ3m2eZjAW2SXW", "Happy": "0I3IaLxHlPVbcraOQnPe8O", "Neutral": "1JEWwdIZ4plNrwZiR791q9", "Sad": "2LQ6KmhFaztR9u0BdgxgP3", "Surprise": "0XAPW78PV0xnv1rVNfrswB"},
    "english":   {"Angry": "6CxwRzURWCThw56m4Vmrft", "Fear": "6wZ4gxjvM4lZUI9mCpEEZg", "Happy": "6iGXb86OaG5gxWnlq9ypI6", "Neutral": "1ilKC968tQD51Wknu3DZbd", "Sad": "175OYU3MMIs4B3XVmsjUQV", "Surprise": "4CtauJ1MhruzcuV8Ebwr9R"},
    "malayalam": {"Angry": "1ogCVt0eMahx5m0mckUqL1", "Fear": "5BvznoXjDfoSSgRNqA3gAB", "Happy": "5aBjj1ONZ6brwl3ZrJHypf", "Neutral": "1XQtIeX9UyC1ofxHgI5Nzh", "Sad": "0u1chCvT9aQrMutKdsSPQY", "Surprise": "3z4gF0rF7xKwarv6NPwEez"},
    "tamil":     {"Angry": "3UuiwqmGkzY30Lr9SSL0Oy", "Fear": "26A8xLh4VzTld0PEHjCabA", "Happy": "11novSbFRfkejl3eTq5tjn", "Neutral": "0qCh3HCO84ablJGgNFtUsr", "Sad": "0VTLfSMrbZP4shhJPa6HhC", "Surprise": "0Oke6LF1Vr3S5fVAsb15am"},
    "kannada":   {"Angry": "3oGNR8kSaCaS9x9Z7uUELv", "Fear": "03QMRDR7XT1ii9GBrKh7SN", "Happy": "5dw996oB6KDiTZnIb3QHFo", "Neutral": "0zvKvMpsPKHrDVwdGEyMor", "Sad": "4p9daVC8BQxmAzZfxML0Zn", "Surprise": "7311RVoS7a1kuoxkCLsPHp"},
}