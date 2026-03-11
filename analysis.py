import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("netflix_titles.csv")

# Display first rows
print(df.head())

# Data Cleaning
df = df.dropna(subset=['country', 'rating'])

# Movies vs TV Shows
content_type = df['type'].value_counts()
print("Movies vs TV Shows:\n", content_type)

plt.figure(figsize=(6,4))
sns.barplot(x=content_type.index, y=content_type.values, palette="pastel")
plt.title("Movies vs TV Shows on Netflix")
plt.ylabel("Number of Titles")
plt.savefig("movies_vs_tvshows.png")
plt.show()

# Top 10 countries producing Netflix content
top_countries = df['country'].value_counts().head(10)
print("Top 10 Countries:\n", top_countries)

plt.figure(figsize=(8,5))
sns.barplot(x=top_countries.values, y=top_countries.index, palette="muted")
plt.title("Top 10 Countries Producing Netflix Content")
plt.xlabel("Number of Titles")
plt.ylabel("Country")
plt.savefig("top_countries.png")
plt.show()

# Release year distribution
plt.figure(figsize=(8,4))
sns.histplot(df['release_year'], bins=20, color="skyblue")
plt.title("Distribution of Netflix Content by Release Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.savefig("release_year_distribution.png")
plt.show()