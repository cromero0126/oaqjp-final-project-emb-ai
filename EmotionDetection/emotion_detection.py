
"""
Emotion Detection Application

This module sends text to the IBM Watson NLP Emotion Predict
service, processes the response, and identifies the dominant emotion.
"""

# 1. IMPORT LIBRARIES
import requests
import json


# 2. DEFINE THE EMOTION DETECTOR FUNCTION

def emotion_detector(text_to_analyze):
    """
    Analyze text using the Watson NLP Emotion Predict service.

    Args:
        text_to_analyze (str): Text to be analyzed.

    Returns:
        dict: Five emotion scores and the dominant emotion.
              All values are None if the server returns status 400.
    """

    # API endpoint for the Watson Emotion Predict service
    url = (
        "https://sn-watson-emotion.labs.skills.network/"
        "v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
    )

    # Header identifying the emotion detection model
    headers = {
        "grpc-metadata-mm-model-id":
            "emotion_aggregated-workflow_lang_en_stock"
    }

    # JSON body containing the text to analyze
    input_json = {
        "raw_document": {
            "text": text_to_analyze
        }
    }

    # Send the POST request to Watson NLP
    response = requests.post(
        url,
        headers=headers,
        json=input_json
    )

    # 1. HANDLE HTTP 400 BAD REQUEST
    if response.status_code == 400:
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }

    # 2. CONVERT RESPONSE TEXT INTO A PYTHON DICTIONARY
    response_data = json.loads(response.text)

    # 3. EXTRACT THE FIVE EMOTION SCORES
    emotions = response_data['emotionPredictions'][0]['emotion']

    # 4. IDENTIFY THE DOMINANT EMOTION
    dominant_emotion = max(emotions, key=emotions.get)

    # 5. RETURN THE FORMATTED EMOTION RESULTS
    formatted_response = {
        'anger': emotions['anger'],
        'disgust': emotions['disgust'],
        'fear': emotions['fear'],
        'joy': emotions['joy'],
        'sadness': emotions['sadness'],
        'dominant_emotion': dominant_emotion
    }

    return formatted_response

