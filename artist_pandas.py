import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

# -------------------------
# LOAD DATA
# -------------------------
data_path = Path("/Users/larissaivanova/Downloads/music data projects")

print("Data folder exists:", data_path.exists())

for file in data_path.glob("*.csv"):
    print("Found CSV:", file.name)

csv_file = data_path / "simulated_spotify_artists.csv"
if not csv_file.exists():
    raise FileNotFoundError(f"Could not find: {csv_file}")

df = pd.read_csv(csv_file)

# -------------------------
# BASIC EDA
# -------------------------
print("\nFIRST 5 ROWS:")
print(df.head())

print("\nLAST 5 ROWS:")
print(df.tail())

print("\nDESCRIPTIVE STATISTICS:")
print(df.describe())

print("\nUNIQUE VALUES PER COLUMN:")
print(df.nunique())

print("\nAVERAGE POPULARITY, FOLLOWERS, AND VIRALITY BY COUNTRY:")
print(
    df.groupby("country")[["popularity", "followers", "virality_index"]]
      .mean()
      .sort_values("popularity", ascending=False)
)

# -------------------------
# PCA (match your dataset columns)
# -------------------------
numeric_cols = [
    "followers", "popularity", "monthly_listeners", "playlist_count",
    "tiktok_mentions", "viral_hits_count", "virality_index",
    "mean_danceability", "mean_energy", "mean_valence",
    "mean_acousticness", "mean_instrumentalness", "mean_tempo"
]

# keep only columns that exist
numeric_cols = [c for c in numeric_cols if c in df.columns]

df_pca_input = df[numeric_cols].dropna()

scaler = StandardScaler()
X_scaled = scaler.fit_transform(df_pca_input)

pca = PCA(n_components=2, random_state=42)
X_pca = pca.fit_transform(X_scaled)

pca_results = df.loc[df_pca_input.index].copy()
pca_results["PC1"] = X_pca[:, 0]
pca_results["PC2"] = X_pca[:, 1]

print("\nEXPLAINED VARIANCE RATIO:")
print(pca.explained_variance_ratio_)
print(f"TOTAL VARIANCE EXPLAINED: {pca.explained_variance_ratio_.sum():.2%}")

loadings = pd.DataFrame(
    pca.components_.T,
    columns=["PC1", "PC2"],
    index=numeric_cols
)

print("\nTOP LOADINGS FOR PC1:")
print(loadings["PC1"].sort_values(ascending=False).head(10))

print("\nTOP LOADINGS FOR PC2:")
print(loadings["PC2"].sort_values(ascending=False).head(10))

plt.figure(figsize=(8, 6))
scatter = plt.scatter(
    pca_results["PC1"],
    pca_results["PC2"],
    c=pca_results["popularity"],
    cmap="viridis",
    alpha=0.7
)
plt.colorbar(scatter, label="Popularity")
plt.title("PCA of Spotify Artists — Colored by Popularity")
plt.xlabel("PC1")
plt.ylabel("PC2")
plt.grid(True)
plt.show()

output_file = data_path / "spotify_pca_results.csv"
pca_results.to_csv(output_file, index=False)
print(f"\nPCA results saved to: {output_file}")

print("\n🎧 PCA Analysis Completed Successfully!")