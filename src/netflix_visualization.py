import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create images folder automatically
os.makedirs("../images", exist_ok=True)

# Load dataset
df = pd.read_csv("../data/netflix_titles.csv")

# Display first 5 rows
print("\nFIRST 5 ROWS")
print(df.head())

# Dataset information
print("\nDATASET INFO")
print(df.info())

# Missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# -----------------------------------
# Movies vs TV Shows
# -----------------------------------
plt.figure(figsize=(6,5))
sns.countplot(x='type', data=df)
plt.title("Movies vs TV Shows")
plt.savefig("../images/movies_vs_tvshows.png")
plt.show()

# -----------------------------------
# Top 10 Countries
# -----------------------------------
plt.figure(figsize=(10,6))
df['country'].value_counts().head(10).plot(kind='bar')
plt.title("Top 10 Countries Producing Netflix Content")
plt.xlabel("Country")
plt.ylabel("Count")
plt.savefig("../images/top_countries.png")
plt.show()

# -----------------------------------
# Content Release Trend
# -----------------------------------
plt.figure(figsize=(10,6))
df['release_year'].value_counts().sort_index().plot()
plt.title("Netflix Content Release Trend")
plt.xlabel("Year")
plt.ylabel("Number of Shows")
plt.savefig("../images/release_trend.png")
plt.show()

# -----------------------------------
# Rating Distribution
# -----------------------------------
plt.figure(figsize=(10,6))
df['rating'].value_counts().head(10).plot(kind='bar')
plt.title("Top Ratings on Netflix")
plt.xlabel("Rating")
plt.ylabel("Count")
plt.savefig("../images/ratings_distribution.png")
plt.show()

print("\nNETFLIX VISUALIZATION COMPLETED SUCCESSFULLY")