import pickle
import numpy as np
import pandas as pd
from sklearn.decomposition import NMF
from sklearn.model_selection import train_test_split
import warnings
warnings.filterwarnings('ignore')

def create_mock_dataset():
    """
    Create a mock movie rating dataset similar to ml-100k
    """
    np.random.seed(42)
    
    # Create mock data
    n_users = 943
    n_movies = 1682
    n_ratings = 100000
    
    # Generate random user-movie pairs
    user_ids = np.random.randint(1, n_users + 1, n_ratings)
    movie_ids = np.random.randint(1, n_movies + 1, n_ratings)
    ratings = np.random.randint(1, 6, n_ratings)
    
    # Create DataFrame
    data = pd.DataFrame({
        'user_id': user_ids,
        'movie_id': movie_ids,
        'rating': ratings
    })
    
    # Remove duplicates
    data = data.drop_duplicates(subset=['user_id', 'movie_id'])
    
    return data

def create_rating_matrix(data):
    """
    Create a user-movie rating matrix
    """
    # Create pivot table
    rating_matrix = data.pivot(index='user_id', columns='movie_id', values='rating')
    
    # Fill NaN with 0 (no rating)
    rating_matrix = rating_matrix.fillna(0)
    
    return rating_matrix

def train_model():
    """
    Train NMF model using mock dataset
    """
    print("Creating mock dataset...")
    
    # Create mock dataset
    data = create_mock_dataset()
    
    # Create rating matrix
    rating_matrix = create_rating_matrix(data)
    
    print("Training NMF model...")
    
    # Initialize and train NMF model
    model = NMF(n_components=100, random_state=42, max_iter=200)
    
    # Fit the model
    user_features = model.fit_transform(rating_matrix)
    movie_features = model.components_
    
    print("Model training completed!")
    
    # Save the trained model components
    model_data = {
        'user_features': user_features,
        'movie_features': movie_features,
        'rating_matrix': rating_matrix,
        'data': data
    }
    
    with open('svd_model.pkl', 'wb') as f:
        pickle.dump(model_data, f)
    
    # Save the rating matrix as trainset
    with open('trainset.pkl', 'wb') as f:
        pickle.dump(rating_matrix, f)
    
    print("Model and trainset saved successfully!")
    
    # Evaluate the model (reconstruct ratings)
    reconstructed = np.dot(user_features, movie_features)
    mse = np.mean((rating_matrix.values - reconstructed) ** 2)
    rmse = np.sqrt(mse)
    
    print(f"Model Performance:")
    print(f"RMSE: {rmse:.4f}")
    
    return model_data, rating_matrix

if __name__ == "__main__":
    train_model() 