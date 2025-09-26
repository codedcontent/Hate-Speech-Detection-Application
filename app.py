import joblib
from flask import Flask, render_template, request, jsonify
from preprocessing.text_preprocessing import preprocess_text
# from tensorflow.keras.models import load_model


app = Flask(__name__)

# Load model and vectorizer
model = joblib.load('./lr_hate_speech_model.pkl')
vectorizer = joblib.load('./vectorizer.pkl')

# TODO: Use the LSTM model as it is the most performant model.
# model = load_model("./lstm_hate_speech_model.h5")
# vectorizer = joblib.load("./lstm_tokenizer.pkl")

# Route for the home page
@app.route('/')
def index():
    return render_template('index.html')

# Route to handle form submission or any backend logic
@app.route('/submit', methods=['POST'])
def submit():
    data = request.get_json()
    name = data.get('name')
    response = {
        'message': f'Hello, {name}!'
    }
    return jsonify(response)

@app.route('/predict', methods=['POST'])
def predict():
    # Get the users text
    text = request.json['userText']
    
    # User text preprocessing
    processed_text = preprocess_text(text)
    text_tfidf = vectorizer.transform([processed_text])
    
    # Make predictions
    prediction = model.predict(text_tfidf)[0]
    confidence = model.predict_proba(text_tfidf).max()
    
    # Return prediction of users text
    return jsonify({'prediction': str(prediction), 'confidence': str(confidence)})

if __name__ == '__main__':
    app.run(debug=True) # debug = True in development mode only
    # app.run() # debug = False in production mode only
