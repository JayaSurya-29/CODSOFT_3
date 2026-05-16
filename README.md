# Movie Recommendation System

A professional, content-based movie recommendation system built with Python and Flask.

## Features
- **Content-based filtering**: Uses TF-IDF and cosine similarity
- **Movie search**: Search movies by title, genre, or director
- **Sorting options**: Recommended, rating, year, title
- **Favorites system**: Save your favorite movies (local storage)
- **Movie details modal**: View complete movie information
- **Fully responsive design**: Works on desktop, tablet, and mobile
- **Modern UI**: Professional gradient design with animations

## Tech Stack
- **Backend**: Python, Flask
- **Recommendation Engine**: Pandas, scikit-learn, NumPy
- **Frontend**: HTML, CSS, JavaScript
- **Styling**: Google Fonts (Inter), custom gradients

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the application:
   ```bash
   python app.py
   ```

3. Open your browser and go to: http://127.0.0.1:5000

## Project Structure
- `app.py`: Flask backend server
- `recommender.py`: Content-based recommendation engine
- `movies.csv`: Movie dataset with 10 popular films
- `templates/index.html`: Main HTML template
- `static/css/style.css`: Styling file
- `main.py`: Simple CLI version (optional)
- `requirements.txt`: List of dependencies

## Author
Jaya Surya
