
import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("NetflixOriginals.csv")
print("Dataset Loaded Successfully")
print(df.head())


df['Premiere'] = pd.to_datetime(df['Premiere'], errors='coerce')


df['Year'] = df['Premiere'].dt.year


df = df.dropna()



genre_count = df['Genre'].value_counts().head(10)

plt.figure()

genre_count.plot(kind='bar')

plt.title("Top 10 Genres in Netflix Originals")
plt.xlabel("Genre")
plt.ylabel("Number of Shows")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("images/genre_distribution.png")
plt.show()



language_count = df['Language'].value_counts().head(10)

plt.figure()

language_count.plot(kind='bar')

plt.title("Top Languages in Netflix Originals")
plt.xlabel("Language")
plt.ylabel("Number of Shows")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("images/language_distribution.png")

plt.show()


status_count = df['Status'].value_counts()

plt.figure()

status_count.plot(kind='bar')

plt.title("Show Status Distribution")
plt.xlabel("Status")
plt.ylabel("Count")

plt.tight_layout()

plt.savefig("images/status_distribution.png")

plt.show()



plt.figure()

plt.hist(df['SeasonsParsed'], bins=10)

plt.title("Distribution of Seasons")
plt.xlabel("Number of Seasons")
plt.ylabel("Number of Shows")

plt.tight_layout()

plt.savefig("images/seasons_distribution.png")

plt.show()



plt.figure()

plt.hist(df['EpisodesParsed'], bins=20)

plt.title("Episodes Distribution")
plt.xlabel("Episodes")
plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig("images/episodes_distribution.png")

plt.show()


year_count = df['Year'].value_counts().sort_index()

plt.figure()

year_count.plot(kind='line', marker='o')

plt.title("Netflix Originals Released Per Year")
plt.xlabel("Year")
plt.ylabel("Number of Shows")

plt.tight_layout()

plt.savefig("images/release_trend.png")

plt.show()

print("All visualizations created and saved in images folder.")