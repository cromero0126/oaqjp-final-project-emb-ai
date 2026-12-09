
"""
Unit Tests for the Emotion Detection Application

This module tests whether emotion_detector correctly identifies
the dominant emotion in five different statements.
"""

# 1. IMPORT REQUIRED LIBRARIES AND APPLICATION FUNCTION
import unittest
from EmotionDetection import emotion_detector


# 2. DEFINE THE UNIT TEST CLASS
class TestEmotionDetection(unittest.TestCase):
    """Test cases for the emotion_detector function."""

    # 3. TEST FOR JOY
    def test_joy(self):
        result = emotion_detector("I am glad this happened")
        self.assertEqual(result['dominant_emotion'], 'joy')

    # 4. TEST FOR ANGER
    def test_anger(self):
        result = emotion_detector("I am really mad about this")
        self.assertEqual(result['dominant_emotion'], 'anger')

    # 5. TEST FOR DISGUST
    def test_disgust(self):
        result = emotion_detector("I feel disgusted just hearing about this")
        self.assertEqual(result['dominant_emotion'], 'disgust')

    # 6. TEST FOR SADNESS
    def test_sadness(self):
        result = emotion_detector("I am so sad about this")
        self.assertEqual(result['dominant_emotion'], 'sadness')

    # 7. TEST FOR FEAR
    def test_fear(self):
        result = emotion_detector("I am really afraid that this will happen")
        self.assertEqual(result['dominant_emotion'], 'fear')


# 8. RUN THE UNIT TESTS
if __name__ == '__main__':
    unittest.main()
