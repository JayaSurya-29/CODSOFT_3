from recommender import ContentBasedRecommender


def main():
    recommender = ContentBasedRecommender('movies.csv')

    print("="*50)
    print("🎬 Simple Movie Recommendation System")
    print("="*50)

    while True:
        print("\nOptions:")
        print("1. List all movies")
        print("2. Get recommendations for a movie")
        print("3. Exit")

        choice = input("\nEnter your choice (1-3): ").strip()

        if choice == '1':
            print("\nAvailable Movies:")
            movies = recommender.list_movies()
            for _, row in movies.iterrows():
                print(f"{row['id']}. {row['title']}")

        elif choice == '2':
            movie_title = input("\nEnter the movie title to get recommendations for: ").strip()
            recommendations = recommender.recommend(movie_title, top_n=5)

            if recommendations is None:
                print(f"Movie '{movie_title}' not found in the database!")
            else:
                print(f"\nTop 5 recommendations for '{movie_title}':")
                print("-"*50)
                for i, (_, row) in enumerate(recommendations.iterrows(), 1):
                    print(f"{i}. {row['title']}")
                    print(f"   Genres: {row['genres']}")
                    print(f"   Director: {row['director']}")
                    print()

        elif choice == '3':
            print("\nGoodbye! 👋")
            break

        else:
            print("\nInvalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
