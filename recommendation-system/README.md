# 🎬 Movie Recommendation System

A complete Python project for a Personalized Movie Recommendation System using the Surprise library and Flask.

## 📁 Project Structure

```
recommendation-system/
├── src/
│   ├── model_train.py       # Train SVD model using Surprise built-in ml-100k
│   └── recommend.py         # Function to return top-N recommendations
├── app/
│   ├── app.py               # Flask app that takes user ID and shows recommendations
│   └── templates/
│       └── index.html       # HTML form and result rendering
├── svd_model.pkl            # Saved trained model
├── trainset.pkl             # Saved trainset
├── requirements.txt          # Python dependencies
├── run.py                   # Main script to run the entire project
└── README.md               # This file
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Complete System

```bash
python run.py
```

This will:
- Check if dependencies are installed
- Train the model (if not already trained)
- Start the Flask web application
- Open your browser to `http://localhost:5000`

## 🔧 Manual Steps (Alternative)

If you prefer to run components separately:

### 1. Train the Model

```bash
cd src
python model_train.py
```

### 2. Run the Flask App

```bash
cd app
python app.py
```

## 📊 Features

- **Dataset**: Uses the built-in MovieLens 100k dataset from Surprise library
- **Algorithm**: SVD (Singular Value Decomposition) for collaborative filtering
- **Model Performance**: Displays RMSE and MAE metrics during training
- **Web Interface**: Clean, responsive web UI for getting recommendations
- **API Endpoint**: REST API available at `/api/recommend/<user_id>`

## 🎯 Usage

1. **Web Interface**: 
   - Enter a user ID (1-943) in the web form
   - Get top 5 movie recommendations with predicted ratings

2. **API Usage**:
   ```bash
   curl http://localhost:5000/api/recommend/1
   ```

3. **Python Script**:
   ```python
   from src.recommend import get_user_recommendations
   recommendations = get_user_recommendations(user_id=1)
   ```

## 📈 Model Details

- **Algorithm**: SVD (Singular Value Decomposition)
- **Parameters**: 
  - n_factors: 100
  - n_epochs: 20
  - lr_all: 0.005
  - reg_all: 0.02
- **Dataset**: MovieLens 100k (100,000 ratings from 943 users on 1682 movies)
- **Evaluation**: RMSE and MAE metrics

## 🔍 Technical Details

### Model Training (`src/model_train.py`)
- Loads the built-in ml-100k dataset
- Splits data into training (75%) and testing (25%) sets
- Trains SVD model with optimized hyperparameters
- Saves model and trainset to pickle files
- Displays model performance metrics

### Recommendation Engine (`src/recommend.py`)
- Loads trained model and trainset
- Finds movies the user hasn't rated
- Predicts ratings for unrated movies
- Returns top 5 recommendations sorted by predicted rating

### Web Application (`app/app.py`)
- Flask web server with two routes:
  - `/`: Home page with user input form
  - `/recommend`: Processes form and displays recommendations
  - `/api/recommend/<user_id>`: REST API endpoint
- Error handling for invalid inputs
- Clean separation of concerns

## 🎨 Web Interface

The web interface features:
- Clean, modern design with responsive layout
- Form validation for user ID input
- Error messages for invalid inputs
- Beautiful display of recommendations with predicted ratings
- Mobile-friendly design

## 📋 Requirements

- Python 3.7+
- Surprise 1.1.3
- Flask 2.3.3
- scikit-learn 1.3.0
- numpy 1.24.3
- pandas 2.0.3

## 🔧 Troubleshooting

### Common Issues:

1. **Model files not found**: Run `python src/model_train.py` first
2. **Import errors**: Make sure all dependencies are installed with `pip install -r requirements.txt`
3. **Port already in use**: Change the port in `app/app.py` or kill the existing process

### Performance Notes:

- First run will take longer due to model training
- Subsequent runs will be faster as the model is already trained
- The ml-100k dataset is automatically downloaded on first use

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Feel free to submit issues and enhancement requests! 