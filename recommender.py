import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class ContentBasedRecommender:
    def __init__(self, data_path):
        self.df = pd.read_csv(data_path)
        self.tfidf_matrix = None
        self.cosine_sim = None
        self._prepare_model()

    def _prepare_model(self):
        features = ['genres', 'director', 'actors', 'description']
        self.df['combined_features'] = self.df[features].apply(
            lambda row: ' '.join(row.values.astype(str)), axis=1
        )
        tfidf = TfidfVectorizer(stop_words='english')
        self.tfidf_matrix = tfidf.fit_transform(self.df['combined_features'])
        self.cosine_sim = cosine_similarity(self.tfidf_matrix, self.tfidf_matrix)

    def recommend(self, movie_title, top_n=5):
        try:
            idx = self.df[self.df['title'] == movie_title].index[0]
        except IndexError:
            return None

        sim_scores = list(enumerate(self.cosine_sim[idx]))
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        sim_scores = sim_scores[1:top_n+1]

        movie_indices = [i[0] for i in sim_scores]
        recommended_movies = self.df.iloc[movie_indices][['title', 'genres', 'director', 'release_year', 'rating']]

        return recommended_movies

    def list_movies(self):
        return self.df[['id', 'title', 'genres', 'director', 'release_year', 'rating']]
