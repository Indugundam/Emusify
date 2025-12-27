import requests
import base64
import secret

# Spotify OAuth flow to get refresh token
# Run this script once to authorize and get the refresh_token

client_id = secret.SPOTIFY_CLIENT_ID
client_secret = secret.SPOTIFY_CLIENT_SECRET
redirect_uri = secret.SPOTIFY_REDIRECT_URI

# Step 1: Get authorization code
auth_url = "https://accounts.spotify.com/authorize"
params = {
    "client_id": client_id,
    "response_type": "code",
    "redirect_uri": redirect_uri,
    "scope": "playlist-read-private playlist-read-collaborative"
}
print("Go to this URL and authorize the app:")
print(f"{auth_url}?client_id={client_id}&response_type=code&redirect_uri={redirect_uri}&scope=playlist-read-private%20playlist-read-collaborative")
print("After authorization, copy the 'code' from the redirect URL.")

auth_code = input("Enter the authorization code: ")

# Step 2: Exchange code for tokens
token_url = "https://accounts.spotify.com/api/token"
data = {
    "grant_type": "authorization_code",
    "code": auth_code,
    "redirect_uri": redirect_uri
}
credentials = base64.b64encode(f"{client_id}:{client_secret}".encode()).decode()
headers = {"Authorization": f"Basic {credentials}"}

response = requests.post(token_url, data=data, headers=headers)
tokens = response.json()

if "refresh_token" in tokens:
    refresh_token = tokens["refresh_token"]
    access_token = tokens["access_token"]
    print("Refresh Token:", refresh_token)
    print("Base64 Credentials:", credentials)
    
    # Get user ID
    user_response = requests.get("https://api.spotify.com/v1/me", headers={"Authorization": f"Bearer {access_token}"})
    user_data = user_response.json()
    if "id" in user_data:
        user_id = user_data["id"]
        print("User ID:", user_id)
        print("\nUpdate secret.py with:")
        print(f'refresh_token = "{refresh_token}"')
        print(f'base_64 = "{credentials}"')
        print(f'user_id = "{user_id}"')
    else:
        print("Error getting user ID:", user_data)
else:
    print("Error:", tokens)