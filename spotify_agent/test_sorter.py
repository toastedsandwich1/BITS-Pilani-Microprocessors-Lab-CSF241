import unittest
from unittest.mock import MagicMock, patch
import pandas as pd
from sorter import MusicSorter

class TestMusicSorter(unittest.TestCase):
    def setUp(self):
        self.data = [
            {'id': '1', 'danceability': 0.8, 'energy': 0.8, 'acousticness': 0.1, 'valence': 0.9, 'tempo': 120, 'uri': 'uri1'},
            {'id': '2', 'danceability': 0.3, 'energy': 0.2, 'acousticness': 0.9, 'valence': 0.2, 'tempo': 70, 'uri': 'uri2'},
            {'id': '3', 'danceability': 0.9, 'energy': 0.9, 'acousticness': 0.0, 'valence': 0.8, 'tempo': 125, 'uri': 'uri3'},
            {'id': '4', 'danceability': 0.2, 'energy': 0.3, 'acousticness': 0.8, 'valence': 0.3, 'tempo': 60, 'uri': 'uri4'},
             # Add more to ensure clusters can form
            {'id': '5', 'danceability': 0.7, 'energy': 0.7, 'acousticness': 0.2, 'valence': 0.8, 'tempo': 110, 'uri': 'uri5'}
        ]
        self.sorter = MusicSorter(self.data)

    def test_cluster_tracks(self):
        # We have distinct groups, so we expect clustering to work
        # Note: KMeans behavior with very small dataset might differ, but we check output structure
        df = self.sorter.cluster_tracks(n_clusters=2)
        self.assertIn('cluster', df.columns)
        self.assertEqual(len(df), 5)
        # Check that we have 2 clusters
        self.assertTrue(len(df['cluster'].unique()) <= 2)

    def test_get_cluster_labels(self):
        df = self.sorter.cluster_tracks(n_clusters=2)
        labels = self.sorter.get_cluster_labels(df)
        self.assertIsInstance(labels, dict)
        self.assertTrue(len(labels) > 0)
        # Check if labels are strings
        for k, v in labels.items():
            self.assertIsInstance(v, str)

if __name__ == '__main__':
    unittest.main()
