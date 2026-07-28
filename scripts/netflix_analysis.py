import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv('data/netflix_sample.csv')

print("=== Netflix Content Analysis ===")
print(f"Total Shows/Movies: {len(df)}\n")

# 1. Movies vs TV Shows
print("Content Type:")
print(df['type'].value_counts())
print("\n")

# 2. Top Countries
print("Top 5 Countries:")
print(df['country'].value_counts().head())
print("\n")

# 3. Rating Distribution
print("Rating Distribution:")
print(df['rating'].value_counts())
print("\n")

# Create Charts
# Chart 1: Movies vs TV Shows
plt.figure(figsize=(8, 5))
df['type'].value_counts().plot(kind='bar', color=['skyblue', 'orange'])
plt.title('Movies vs TV Shows on Netflix')
plt.xlabel('Type')
plt.ylabel('Count')
plt.xticks(rotation=0)
plt.savefig('images/chart1_movies_vs_tv.png')
plt.close()

# Chart 2: Top 5 Countries
plt.figure(figsize=(8, 5))
df['country'].value_counts().head(5).plot(kind='bar', color='green')
plt.title('Top 5 Countries Producing Content')
plt.xlabel('Country')
plt.ylabel('Number of Shows/Movies')
plt.xticks(rotation=45)
plt.savefig('images/chart2_countries.png')
plt.close()

print("✅ Analysis completed!")
print("Charts saved in the 'images' folder.")