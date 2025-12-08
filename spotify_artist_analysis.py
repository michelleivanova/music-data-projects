#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Spotify Artist EDA + PCA Analysis
Created on Wed Oct 22 22:30:42 2025
@author: lMichelleIvanova

This script performs exploratory data analysis (EDA) and
Principal Component Analysis (PCA) on simulated Spotify artist data.
"""



import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from pathlib import Path
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt


data_path = Path("/Users/MichelleIvanova/Downloads/music data projects")

print("Data folder exists:", data_path.exists())

for file in data_path.glob("*.csv"):
    print("Found CSV:", file.name)
    
df = pd.read_csv(data_path / "simulated_spotify_artists.csv")


print("\nFIRST 5 ROWS:")
print(df.head())
print("\nLAST 5 ROWS:")
print(df.tail())
print("\nDESCRIPTIVE STATISTICS:")
print(df.describe())
print("\nUNIQUE VALUES PER COLUMN:")
print(df.nunique())


print("\nAVERAGE POPULARITY, FOLLOWERS, AND VIRALITY BY COUNTRY:")
print(df.groupby("country")[["popularity", "followers", "virality_index"]]
      .mean()
      .sort_values("popularity", ascending=False)
)


artist_counts = df.groupby("country")["artist_id"].count().reset_index()
artist_counts.columns = ["country", "artist_count"]
merged_df = pd.merge(df, artist_counts, on="country", how="left")
print("\nMERGED ARTIST COUNT PREVIEW:")
print(merged_df[["artist_name", "country", "artist_count"]].head())


print("\nAVERAGE POPULARITY:", round(df["popularity"].mean(), 2))
print("MEDIAN POPULARITY:", round(df["popularity"].median(), 2))
print("MOST COMMON ARTIST NAME:", df["artist_name"].mode()[0])

# 
# PCA Analysis
# 
print("\n======================")
print("🔍 PERFORMING PCA ANALYSIS")
print("======================")

# Select numeric features only (you can adjust columns here)
numeric_cols = [
    "followers", "popularity", "monthly_listeners", "playlist_count",
    "tiktok_mentions", "viral_hits_count", "virality_index",
    "mean_danceability", "mean_energy", "mean_valence",
    "mean_acousticness", "mean_instrumentalness", "mean_tempo"
]

# Drop missing values in selected columns
df_pca = df[numeric_cols].dropna()

# Standardize (important before PCA)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(df_pca)

# Perform PCA (2 components for visualization)
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

# Create a new DataFrame for PCA results
pca_df = pd.DataFrame(
    data=X_pca,
    columns=["PC1", "PC2"]
)

# Merge PCA components with original metadata
pca_df = pd.concat([df.reset_index(drop=True), pca_df], axis=1)

# Display explained variance
print("\nEXPLAINED VARIANCE RATIO PER COMPONENT:")
print(pca.explained_variance_ratio_)
print(f"TOTAL VARIANCE EXPLAINED: {pca.explained_variance_ratio_.sum():.2%}")

# =======================
# 🎨 Plot PCA
# =======================
plt.figure(figsize=(8,6))
scatter = plt.scatter(
    pca_df["PC1"],
    pca_df["PC2"],
    c=pca_df["popularity"],
    cmap="viridis",
    alpha=0.7
)
plt.colorbar(scatter, label="Popularity")
plt.title("PCA of Spotify Artists — Colored by Popularity")
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.grid(True)
plt.show()

# =======================
# 🧩 Interpret Component Loadings
# =======================
loadings = pd.DataFrame(
    pca.components_.T,
    columns=["PC1", "PC2"],
    index=numeric_cols
)
print("\nTOP FEATURES CONTRIBUTING TO EACH COMPONENT:")
print(loadings.sort_values(by="PC1", ascending=False).head(10))

# =======================
# ✅ Save PCA Results
# =======================
output_file = data_path / "spotify_pca_results.csv"
pca_df.to_csv(output_file, index=False)
print(f"\nPCA results saved to: {output_file}")

# =======================
# END
# =======================
print("\n🎧 PCA Analysis Completed Successfully!")

# ---- STANDARDIZE FEATURES ----
features = ['acousticness', 'danceability', 'energy', 'instrumentalness',
            'liveness', 'speechiness', 'valence', 'tempo']

X = df[features].values
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# ---- PCA ----
pca = PCA(n_components=2)
principal_components = pca.fit_transform(X_scaled)

df_pca = pd.DataFrame(data=principal_components,
                      columns=['PC1', 'PC2'])

df_pca['genre'] = df['genre']  # keep genre for plotting

