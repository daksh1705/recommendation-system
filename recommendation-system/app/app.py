from flask import Flask, render_template, request, jsonify
import sys
import os

app = Flask(__name__)

@app.route('/')
def index():
    """
    Home page with user input form
    """
    return render_template('index.html')

@app.route('/recommend', methods=['POST'])
def recommend():
    """
    Get movie recommendations for a given user ID
    """
    try:
        user_id = int(request.form['user_id'])
        
        # Get recommendations
        recommendations = get_user_recommendations(user_id)
        
        if not recommendations:
            return render_template('index.html', 
                                error="No recommendations found for this user ID. Please try a different user ID (1-943).",
                                user_id=user_id)
        
        return render_template('index.html', 
                            recommendations=recommendations, 
                            user_id=user_id)
    
    except ValueError:
        return render_template('index.html', 
                            error="Please enter a valid user ID (number between 1-943).")
    except Exception as e:
        return render_template('index.html', 
                            error=f"An error occurred: {str(e)}")

@app.route('/api/recommend/<int:user_id>')
def api_recommend(user_id):
    """
    API endpoint for getting recommendations
    """
    try:
        recommendations = get_user_recommendations(user_id)
        return jsonify({
            'user_id': user_id,
            'recommendations': recommendations
        })
    except Exception as e:
        return jsonify({
            'error': str(e)
        }), 400

if __name__ == '__main__':
    # Check if model files exist
    model_path = os.path.join(os.path.dirname(__file__), '..', 'svd_model.pkl')
    trainset_path = os.path.join(os.path.dirname(__file__), '..', 'trainset.pkl')
    
    # Add the src directory to the path so we can import our modules
    src_path = os.path.join(os.path.dirname(model_path), 'src')
    sys.path.append(src_path)
    
    # Import the recommendation function
    from recommend import get_user_recommendations
    
    if not os.path.exists(model_path) or not os.path.exists(trainset_path):
        print("Model files not found. Please run model_train.py first.")
        print("Run: python src/model_train.py")
        sys.exit(1)
    
    print("Starting Flask app...")
    print("Open your browser and go to: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000) 