import os

import spotipy
from dotenv import load_dotenv
from spotipy.oauth2 import SpotifyOAuth

def display_devices(spotify_client):
    devices_response = spotify_client.devices()
    devices = devices_response.get("devices", [])

    print(f"Found {len(devices)} Spotify device(s)")

    if not devices:
        print("No Spotify playback devices are currently available.")
        return []

    for device in devices:
        name = device.get("name", "Unknown device")
        device_type = device.get("type", "Unknown type")
        is_active = device.get("is_active", False)
        volume = device.get("volume_percent")

        volume_text = f"{volume}%" if volume is not None else "Unknown"

        print(
            f"- {name} | type: {device_type} | "
            f"Active: {is_active} | Volume: {volume_text}"
        )

    return devices
 
def display_track(item):
    if not item:
        print("No current track information is available.")
        return

    track_name = item.get("name", "Unknown track")
    artists = item.get("artists", [])

    artist_names = []

    for artist in artists:
        artist_names.append(artist.get("name", "Unknown artist"))

    artist_text = ", ".join(artist_names) if artist_names else "Unknown artist"

    print(f"Track: {track_name}")
    print(f"Artist(s): {artist_text}") 

def display_playback(spotify_client):
    playback = spotify_client.current_playback()

    if not playback:
        print("No current Spotify playback information is available. ")
        return 
    
    is_playing = playback.get("is_playing", False)
    playback_state = "playing" if is_playing else "paused"

    print(f"Playback state: {playback_state}")

    item = playback.get("item")
    display_track(item)

    return playback

def toggle_playback(spotify_client, playback):
    device = playback.get("device", {})
    device_id = device.get("id")
    is_playing = playback.get("is_playing", False)

    if not device_id:
        print("No active Spotify device is available for playback control.")
        return

    if is_playing:
        spotify_client.pause_playback(device_id=device_id)
        print("Playback paused.")
    else:
        spotify_client.start_playback(device_id=device_id)
        print("playback resumed.") 
    
 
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
    
    devices = display_devices(spotify)
    if not devices:
        return
    
    playback = display_playback(spotify)
    if not playback:
        return
    command = input("Enter a command (toggle or exit): ").strip().lower()

    if command == "toggle":
        toggle_playback(spotify, playback)
    elif command == "exit":
        print("No playback changes were made.")
    else:
        print("Unknown command. No playback changes were made.")
        
if __name__ == "__main__":
    main() 