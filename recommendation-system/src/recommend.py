import pickle
import numpy as np
import pandas as pd
import os

def load_model_and_trainset():
    """
    Load the trained model and trainset from saved files
    """
    try:
        # Get the directory where this script is located
        current_dir = os.path.dirname(os.path.abspath(__file__))
        parent_dir = os.path.dirname(current_dir)
        
        model_path = os.path.join(parent_dir, 'svd_model.pkl')
        trainset_path = os.path.join(parent_dir, 'trainset.pkl')
        
        with open(model_path, 'rb') as f:
            model_data = pickle.load(f)
        
        with open(trainset_path, 'rb') as f:
            rating_matrix = pickle.load(f)
        
        return model_data, rating_matrix
    except FileNotFoundError:
        print("Model files not found. Please run model_train.py first.")
        return None, None

def get_top_recommendations(user_id, n_recommendations=5):
    """
    Get top N movie recommendations for a given user ID
    
    Args:
        user_id (int): The user ID to get recommendations for
        n_recommendations (int): Number of recommendations to return
    
    Returns:
        list: List of tuples (movie_id, predicted_rating)
    """
    model_data, rating_matrix = load_model_and_trainset()
    
    if model_data is None or rating_matrix is None:
        return []
    
    # Get user features and movie features
    user_features = model_data['user_features']
    movie_features = model_data['movie_features']
    
    # Check if user exists in the matrix
    if user_id not in rating_matrix.index:
        print(f"User {user_id} not found in the dataset")
        return []
    
    # Get user index
    user_idx = rating_matrix.index.get_loc(user_id)
    
    # Get user's actual ratings
    user_ratings = rating_matrix.iloc[user_idx]
    
    # Get movies the user hasn't rated (rating = 0)
    unrated_movies = user_ratings[user_ratings == 0].index.tolist()
    
    if not unrated_movies:
        print(f"No unrated movies found for user {user_id}")
        return []
    
    # Predict ratings for unrated movies
    predictions = []
    user_feature = user_features[user_idx]
    
    for movie_id in unrated_movies:
        movie_idx = rating_matrix.columns.get_loc(movie_id)
        movie_feature = movie_features[:, movie_idx]
        
        # Predict rating using dot product
        predicted_rating = np.dot(user_feature, movie_feature)
        
        # Clip to valid rating range (1-5)
        predicted_rating = np.clip(predicted_rating, 1, 5)
        
        predictions.append((movie_id, predicted_rating))
    
    # Sort by predicted rating (descending) and return top N
    predictions.sort(key=lambda x: x[1], reverse=True)
    top_recommendations = predictions[:n_recommendations]
    
    return top_recommendations

def get_user_recommendations(user_id):
    """
    Get top 5 movie recommendations for a given user ID
    
    Args:
        user_id (int): The user ID to get recommendations for
    
    Returns:
        list: List of dictionaries with movie_id and predicted_rating
    """
    recommendations = get_top_recommendations(user_id, 5)
    
    result = []
    for movie_id, predicted_rating in recommendations:
        result.append({
            'movie_id': movie_id,
            'predicted_rating': round(predicted_rating, 2)
        })
    
    return result

if __name__ == "__main__":
    # Test the recommendation function
    user_id = 1
    recommendations = get_user_recommendations(user_id)
    
    print(f"Top 5 recommendations for user {user_id}:")
    for i, rec in enumerate(recommendations, 1):
        print(f"{i}. Movie ID: {rec['movie_id']}, Predicted Rating: {rec['predicted_rating']}") 