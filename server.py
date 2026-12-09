
"""
Flask Web Application for Emotion Detection

This module provides a browser interface for the
IBM Watson NLP emotion detection application.
"""

# 1. IMPORT REQUIRED LIBRARIES AND APPLICATION FUNCTION
from flask import Flask, render_template, request
from EmotionDetection import emotion_detector


# 2. CREATE THE FLASK APPLICATION
app = Flask(__name__)


# 3. DEFINE THE HOME PAGE ROUTE
@app.route('/')
def home():
    """
    Display the application's home page.

    Returns:
        Rendered HTML template.
    """
    return render_template('index.html')


# 4. DEFINE THE EMOTION DETECTOR ROUTE
@app.route('/emotionDetector')
def emotion_detector_route():
    """
    Receive text from the browser and return its emotion analysis.

    Returns:
        A formatted string containing emotion scores
        and the dominant emotion.
    """

    # Retrieve the submitted text from the browser request
    text_to_analyze = request.args.get('textToAnalyze')

    # Analyze the submitted text
    response = emotion_detector(text_to_analyze)

    # Handle invalid or blank input
    if response['dominant_emotion'] is None:
        return "Invalid text! Please try again!"

    # Extract the individual emotion scores
    anger = response['anger']
    disgust = response['disgust']
    fear = response['fear']
    joy = response['joy']
    sadness = response['sadness']
    dominant_emotion = response['dominant_emotion']

    # Format the response for display in the browser
    formatted_response = (
        f"For the given statement, the system response is "
        f"'anger': {anger}, 'disgust': {disgust}, "
        f"'fear': {fear}, 'joy': {joy} and "
        f"'sadness': {sadness}. "
        f"The dominant emotion is {dominant_emotion}."
    )

    return formatted_response


# 5. START THE FLASK DEVELOPMENT SERVER
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
