import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

movies = {
    'title': ['Dhurandhar', 'Ye Jawani hai Deewani', 'Lukka Chuppi', 'Shershah', 'Raid 2','Animal','Saiyaara','Border 2','Bahubali','Pushpa'],
    'genre': ['action hero', 'romcom', 'romcom', 'action', 'thriller','action','romantic','action','historical epic','action']
}

df = pd.DataFrame(movies)

cv = CountVectorizer()
matrix = cv.fit_transform(df['genre'])

similarity = cosine_similarity(matrix)

def recommend(movie):
    movie = movie.strip().lower()

    matches = df[df['title'].str.lower() == movie]

    if matches.empty:
        print("Movie not found")
        print("Available movies:", ", ".join(df['title']))
        return

    idx = matches.index[0]
    scores = list(enumerate(similarity[idx]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)[1:3]

    print("Recommended movies:")
    for i in scores:
        print(df.iloc[i[0]]['title'])

movie_name = input("Enter your favourite movie name: ")
recommend(movie_name)
