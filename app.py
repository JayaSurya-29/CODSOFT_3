from flask import Flask, render_template, request, jsonify
from recommender import ContentBasedRecommender

app = Flask(__name__)
recommender = ContentBasedRecommender('movies.csv')


@app.route('/')
def index():
    movies = recommender.list_movies().to_dict('records')
    return render_template('index.html', movies=movies)


@app.route('/recommend', methods=['POST'])
def recommend():
    data = request.get_json()
    movie_title = data.get('movie_title')
    recommendations = recommender.recommend(movie_title, top_n=5)

    if recommendations is None:
        return jsonify({'error': 'Movie not found'}), 404

    return jsonify({'recommendations': recommendations.to_dict('records')})


if __name__ == '__main__':
    app.run(debug=True, port=5000)
