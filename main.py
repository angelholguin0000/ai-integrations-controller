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
    
    devices_response = spotify.devices()
    devices = devices_response.get("devices", [])

    print(f"Found {len(devices)} Spotify device(s)")

    if not devices:
        print("No Spotify playback devices are currently available.")
        return
    
    for device in devices:
        name = device.get("name", "Unknown decive")
        device_type = device.get("type", "Unknown type")
        is_active = device.get("is_active", False)
        volume = device.get("volume_percent")

        volume_text = f"{volume}%" if volume is not None else "Unknown"

        print(
            f"- {name} | type: {device_type} | "
            f"Active: {is_active} | Volume: {volume_text}"
        )

    playback = spotify.current_playback()

    if not playback:
        print("No current Spotify playback information is available.")
        return

    is_playing = playback.get("is_playing", False)
    playback_state = "Playing" if is_playing else "Paused"

    print(f"Playback state: {playback_state}")

    item = playback.get("item")

    if not item:
        print("No current track information is available.")
        return

    track_name = item.get("name", "Unknown track")
    artists = item.get("artists", [])

    artist_names = [] 

    for artist in artists:
        artist_names.append(artist.get("name", "Unknown artist"))

    artists_text = ", ".join(artist_names) if artist_names else "Unknown artist"

    print(f"Track: {track_name}")
    print(f"Artist(s): {artists_text}")

if __name__ == "__main__":
    main() 