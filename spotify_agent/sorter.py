import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

class MusicSorter:
    def __init__(self, data):
        """
        Initialize with a list of track dictionaries containing audio features.
        data example: [{'id': '...', 'danceability': 0.5, ...}, ...]
        """
        self.df = pd.DataFrame(data)

    def cluster_tracks(self, n_clusters=4):
        """
        Clusters tracks based on audio features.
        Returns the dataframe with a 'cluster' column.
        """
        # Features relevant for clustering mood/style
        features = ['danceability', 'energy', 'acousticness', 'valence', 'tempo']

        # Filter out tracks that might not have features (if any are None)
        df_clean = self.df.dropna(subset=features)

        if df_clean.empty:
            return df_clean

        scaler = StandardScaler()
        scaled_features = scaler.fit_transform(df_clean[features])

        kmeans = KMeans(n_clusters=n_clusters, random_state=42)
        df_clean['cluster'] = kmeans.fit_predict(scaled_features)

        return df_clean

    def get_cluster_labels(self, df):
        """
        Generates simple descriptive names for clusters based on their centroids/average features.
        """
        cluster_info = {}
        for cluster_id in df['cluster'].unique():
            cluster_df = df[df['cluster'] == cluster_id]
            avg_energy = cluster_df['energy'].mean()
            avg_valence = cluster_df['valence'].mean()
            avg_dance = cluster_df['danceability'].mean()

            # Simple heuristic naming
            if avg_energy > 0.7 and avg_valence > 0.6:
                label = "High Energy & Happy"
            elif avg_energy > 0.7 and avg_valence <= 0.6:
                label = "Intense & Mood"
            elif avg_energy <= 0.4 and avg_valence > 0.6:
                label = "Chill & Happy"
            elif avg_energy <= 0.4 and avg_valence <= 0.4:
                label = "Sad & Slow"
            elif avg_dance > 0.8:
                label = "Dance Party"
            else:
                label = f"Vibe Mix {cluster_id + 1}"

            cluster_info[cluster_id] = label

        return cluster_info
