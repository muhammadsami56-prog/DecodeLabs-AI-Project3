movies = {
    "Inception": ["sci-fi", "action", "thriller"],
    "Interstellar": ["sci-fi", "space", "drama"],
    "John Wick": ["action", "crime"],
    "Titanic": ["romance", "drama"],
    "Avengers": ["action", "sci-fi", "superhero"],
    "The Conjuring": ["horror", "thriller"],

    "Spider-Man": ["action", "superhero"],
    "Batman": ["action", "crime"],
    "Joker": ["crime", "drama"],
    "Frozen": ["animation", "family"],
    "Doctor Strange": ["action", "sci-fi", "superhero"]
}

user_input = input("Enter your favorite genres: ")

preferences = [
    genre.strip().lower()
    for genre in user_input.split(",")
]

recommendations = []

for movie, genres in movies.items():

    score = len(
        set(preferences) &
        set(genres)
    )

    if score > 0:
        recommendations.append((movie, score))

recommendations.sort(
    key=lambda x: x[1],
    reverse=True
)

print("\nRecommended Movies:\n")

for movie, score in recommendations:
    print(movie, "Match Score:", score)

    