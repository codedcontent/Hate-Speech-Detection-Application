# Hate Speech Detection Application

This project represents the first stage of an application designed to detect hate speech on social media platforms. It leverages a natural language processing (NLP) pipeline to analyze text, predict whether it contains hate speech, and display the result on a user-friendly frontend.

## Features

- **Fullstack Architecture:** Combines a fully functional Flask-based backend with a responsive frontend.
- **NLP Pipeline:** Processes and analyzes text input for hate speech detection.
- **Model Selection:** Choose from multiple pre-trained models for predictions.
- **Reusable Models:** Trained models are serialized and packaged using `pickle` for seamless reuse.

## How It Works

1. User submits a text via the frontend.
2. The backend processes the input through the NLP pipeline and makes a prediction.
3. The result (hate speech or not) is sent back to the frontend for display.

## Installation

Follow these steps to set up the application:

1. **Clone the Project:**

   ```bash
   git clone <repository-url>
   cd <repository-folder>
   ```

2. **Install Dependencies:**
   Ensure you have Python installed, then run:

   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application:**
   Start the Flask server:

   ```bash
   python app.py
   ```

   Access the application in your browser at `http://localhost:5000`.

## Usage

1. Enter text in the input field on the frontend.
2. Choose the desired model for prediction on the backend code.
3. Submit the text to see whether it is classified as hate speech.

## Notes

- The NLP models are pre-trained and optimized for this task. They can be updated or replaced by adding new models to the `/models` directory which is coming soon.
- For development and debugging, Flask's development server can be used, but for production, a WSGI server like `gunicorn` is recommended.

## Enjoy Using It

Feel free to contribute by submitting pull requests or reporting issues. Happy coding!
# Hate-Speech-Detection-Application
