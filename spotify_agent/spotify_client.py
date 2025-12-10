import spotipy
from spotipy.oauth2 import SpotifyOAuth
import os

class SpotifyClient:
    def __init__(self, client_id=None, client_secret=None, redirect_uri=None):
        self.scope = "user-library-read playlist-modify-public playlist-modify-private"

        # If credentials are not passed, spotipy will look for them in env vars
        self.sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
            client_id=client_id,
            client_secret=client_secret,
            redirect_uri=redirect_uri,
            scope=self.scope,
            open_browser=False # Important for server/headless environments
        ))

    def get_user_id(self):
        """Fetches the current user's ID."""
        return self.sp.current_user()['id']

    def fetch_saved_tracks(self, limit=1000):
        """
        Fetches the user's saved tracks.
        Returns a list of dictionaries with track info.
        """
        results = []
        offset = 0
        batch_size = 50

        while len(results) < limit:
            response = self.sp.current_user_saved_tracks(limit=batch_size, offset=offset)
            items = response['items']

            if not items:
                break

            for item in items:
                track = item['track']
                results.append({
                    'id': track['id'],
                    'name': track['name'],
                    'artist': track['artists'][0]['name'],
                    'uri': track['uri']
                })

            offset += batch_size

            # Check if we've reached the total saved tracks or the limit
            if offset >= response['total']:
                break

        return results[:limit]

    def get_audio_features(self, track_ids):
        """
        Fetches audio features for a list of track IDs.
        Spotify API allows up to 100 IDs per request.
        """
        features_list = []

        # Chunk track_ids into batches of 100
        for i in range(0, len(track_ids), 100):
            batch = track_ids[i:i+100]
            features = self.sp.audio_features(batch)
            features_list.extend(features)

        return features_list

    def create_playlist(self, name, description="Created by AI Agent"):
        """Creates a new playlist for the current user."""
        user_id = self.get_user_id()
        playlist = self.sp.user_playlist_create(user_id, name, public=True, description=description)
        return playlist['id']

    def add_tracks_to_playlist(self, playlist_id, track_uris):
        """Adds tracks to a playlist."""
        # Spotify allows adding max 100 tracks per request
        for i in range(0, len(track_uris), 100):
            batch = track_uris[i:i+100]
            self.sp.playlist_add_items(playlist_id, batch)
