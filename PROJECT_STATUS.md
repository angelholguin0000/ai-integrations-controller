# Project Status

## Completed

- Created and activated a Python virtual environment.
- Initialized Git and published the project to GitHub.
- Protected `.env`, `.cache`, and `.venv` with `.gitignore`.
- Registered the Spotify developer application.
- Implemented secure OAuth authentication with Spotipy.
- Retrieved the authorized Spotify profile.
- Discovered available Spotify Connect devices.
- Displayed device names, types, active states, and volumes.
- Detected whether playback is playing or paused.
- Displayed the current track and all credited artists.
- Refactored device, track, playback, and control logic into reusable functions.
- Implemented safe interactive `toggle` and `exit` commands.
- Implemented pause and resume control for the active Spotify device.
- Successfully tested playback control on both the computer and a phone.

## Current State

The application securely authenticates with Spotify, displays available devices and current playback information, and can pause or resume playback on the active Spotify Connect device.

The code is organized into reusable functions, and cross-device playback control is working locally.

## Known Problems

- Spotify’s device list is dynamic, so inactive devices may appear or disappear between requests.
- Playback commands require an available active Spotify Connect device.
- The program currently handles only one command per execution.

## Exact Next Step

Add explicit commands for pausing, resuming, skipping to the next track, and returning to the previous track. Then begin organizing command handling into a reusable function.