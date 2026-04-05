# ── spotify_client.py ──
# Spotify removed their recommendations endpoint in 2024.
# We now use the Search API instead — it still works perfectly.
# We search for songs using mood-based keywords and genres.

import os
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from dotenv import load_dotenv

load_dotenv()

# Each mood maps to a search query we send to Spotify
# These are just like what you'd type into the Spotify search bar
MOOD_SEARCH = {
    'happy':      'happy upbeat feel good pop',
    'sad':        'sad emotional heartbreak acoustic',
    'energetic':  'high energy workout pump up',
    'calm':       'calm relaxing peaceful ambient',
    'angry':      'intense angry rock metal',
    'romantic':   'romantic love songs r&b',
    'focused':    'focus study concentration instrumental',
    'nostalgic':  'nostalgic throwback 2000s hits',
    'party':      'party dance club hits',
    'sleep':      'sleep relaxing soft instrumental',
    'confident':  'confident boss power hip hop',
    'chill':      'chill vibes lo-fi mellow',
}


def get_spotify():
    auth = SpotifyClientCredentials(
        client_id=os.getenv('SPOTIFY_CLIENT_ID'),
        client_secret=os.getenv('SPOTIFY_CLIENT_SECRET')
    )
    return spotipy.Spotify(auth_manager=auth)


def get_tracks(mood: str, limit: int = 10) -> list:
    """
    Searches Spotify for songs matching the mood.
    Uses the search API which is still fully available.
    """

    # Get the search query for this mood, fall back to calm
    query = MOOD_SEARCH.get(mood, MOOD_SEARCH['calm'])

    sp = get_spotify()

    try:
        # Search Spotify for tracks matching our query
        results = sp.search(
            q=query,
            type='track',
            limit=limit
        )

        # Build our track list from the results
        tracks = []
        for item in results['tracks']['items']:
            tracks.append({
                'name':        item['name'],
                'artist':      item['artists'][0]['name'],
                'album':       item['album']['name'],
                'image':       item['album']['images'][0]['url'] if item['album']['images'] else '',
                'preview_url': item.get('preview_url', None),
                'spotify_url': item['external_urls']['spotify'],
                'duration_ms': item['duration_ms'],
                'mood':        mood.capitalize()
            })

        return tracks

    except Exception as e:
        print(f"Spotify error: {e}")
        return []
