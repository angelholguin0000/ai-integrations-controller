# AI Integrations Controller

A personal Python project for learning secure API authentication and building music playback controls with the Spotify Web API.


## Current Status

The application securely authenticates with Spotify, lists available Spotify Connect devices, displays the current playback state and track, and can safely pause or resume playback on the active device.

Playback control has been successfully tested on both the local computer and a phone through Spotify Connect.

## Current Features

- Secure configuration with environment variables
- OAuth authorization through Spotify
- Protected local token caching
- Retrieval of the authorized Spotify profile
- Discovery of available Spotify Connect devices
- Readable device name, type, active state, and volume output
- Playing and paused state detection
- Current track and credited artist display
- Modular functions for devices, tracks, playback, and controls
- Safe interactive `toggle` and `exit` commands
- Pause and resume control on the active Spotify device
- Cross-device control through Spotify Connect
- Helpful handling for missing devices, playback, or track information

## Technologies

- Python
- Spotify Web API
- Spotipy
- python-dotenv
- Git

## Security

Real credentials are stored in a local `.env` file that is excluded from Git. OAuth tokens are stored in a local `.cache` file that is also excluded.

The public `.env.example` documents the required environment variables without containing private values.

## Setup

1. Create the virtual environment:

   ```powershell
   python -m venv .venv
   ```

2. Activate it in PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

3. Install the dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

4. Copy `.env.example` to `.env`.

5. Add your own Spotify application credentials to `.env`.

6. Run the program:

   ```powershell
   python main.py
   ```

7. Approve the requested Spotify permissions in the browser.


## Roadmap

- [x] Detect active Spotify devices
- [x] Read the current playback state
- [x] Add pause and resume playback controls
- [ ] Add next and previous track commands
- [ ] Add volume controls
- [ ] Add device-selection controls
- [ ] Add an AI command-interpretation layer
- [ ] Reuse the architecture for future integrations such as Notion