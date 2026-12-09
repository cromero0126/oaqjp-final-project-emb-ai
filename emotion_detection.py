
"""
Emotion Detection Application

This module sends text to the IBM Watson NLP Emotion Predict
service and returns the response received from the service.
"""

# 1. IMPORT LIBRARIES
import requests


# 2. DEFINE THE EMOTION DETECTOR FUNCTION
def emotion_detector(text_to_analyze):
    """
    Analyze text using the Watson NLP Emotion Predict service.

    Args:
        text_to_analyze (str): Text to be analyzed.

    Returns:
        str: The response body returned by the Watson service.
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

    # Return the response body as text
    return response.text
