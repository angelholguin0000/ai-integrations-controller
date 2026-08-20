import os

import spotipy
from dotenv import load_dotenv
from spotipy.oauth2 import SpotifyOAuth


def main():
    load_dotenv()

    client_id = os.getenv("SPOTIFY_CLIENT_ID")
    client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")
    redirect_uri = os.getenv("SPOTIFY_REDIRECT_URI")

    if not client_id or not client_secret or not redirect_uri:
        print("Spotify configuration is incomplete.")
        return

    scopes = [
        "user-read-playback-state",
        "user-modify-playback-state",
    ]

    spotify = spotipy.Spotify(
        auth_manager=SpotifyOAuth(
            client_id=client_id,
            client_secret=client_secret,
            redirect_uri=redirect_uri,
            scope=scopes,
        )
    )

    profile = spotify.current_user()
    display_name = profile.get("display_name") or "Spotify user"

    print(f"connected securely as {display_name}.") 
    


if __name__ == "__main__":
    main() 