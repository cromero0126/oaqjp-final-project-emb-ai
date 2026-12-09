# Emotion Detection Application

A Python-based web application that analyzes text and identifies the emotions expressed by the writer using the IBM Watson Natural Language Processing (NLP) Emotion Predict service.

The application detects five emotions: **anger, disgust, fear, joy, and sadness**. It also identifies the dominant emotion and presents the results through a simple web interface built with Flask.

## Project Overview

The Emotion Detection Application demonstrates how to integrate a cloud-based AI service into a Python application.

Users enter a sentence through a web interface. The application sends the text to the IBM Watson NLP Emotion Predict service, processes the response, and displays the emotion scores along with the dominant emotion.

This project was completed as the final project for the IBM course on Coursera.

**Final project evaluation: 16/16 (100%)**

## Features

- **Emotion Detection:** Identifies anger, disgust, fear, joy, and sadness.
- **Dominant Emotion Identification:** Determines which emotion has the highest prediction score.
- **Watson NLP Integration:** Communicates with IBM Watson's cloud-based NLP service through an HTTP POST request.
- **Web Interface:** Provides a browser-based interface using Flask.
- **Error Handling:** Handles invalid or blank input and returns an appropriate message.
- **Unit Testing:** Includes automated tests for all five emotion categories.
- **Code Quality:** Analyzed using Pylint, achieving a score of 10.00/10.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| IBM Watson NLP | AI-powered emotion prediction |
| Requests | HTTP communication with the NLP service |
| Flask | Web application framework |
| HTML | Web page structure |
| CSS | Interface styling |
| JavaScript | Browser-side interaction |
| Unittest | Automated testing |
| Pylint | Static code analysis |

## Project Structure

```text
oaqjp-final-project-emb-ai/
│
├── EmotionDetection/
│   ├── __init__.py
│   └── emotion_detection.py
│
├── static/
│   └── mywebscript.js
│
├── templates/
│   └── index.html
│
├── screenshots/
│   ├── 6b_deployment_test.png
│   └── 7c_error_handling_interface.png
│
├── server.py
├── test_emotion_detection.py
└── README.md
```

## Application Screenshots

### Emotion Detection Interface

The application analyzes a submitted statement and displays the prediction scores for all five emotions, along with the dominant emotion.

![Emotion Detection](screenshots/6b_deployment_test.png)

### Error Handling

The application also handles invalid or blank input by displaying an appropriate error message.

![Error Handling](screenshots/7c_error_handling_interface.png)

## How It Works

The application follows a simple request and response workflow:

1. The user enters a statement in the web interface.
2. JavaScript sends the text to the Flask application.
3. Flask receives the request and calls the `emotion_detector()` function.
4. The function sends the text to the IBM Watson NLP Emotion Predict service.
5. The service returns emotion prediction scores in JSON format.
6. Python processes the response and identifies the dominant emotion.
7. Flask returns the results to the browser for display.

### Example

**Input:**

```text
I think I am having fun
```

The application identifies **joy** as the dominant emotion and returns the prediction scores for all five emotions.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/cromero0126/oaqjp-final-project-emb-ai.git
```

### 2. Navigate to the project directory

```bash
cd oaqjp-final-project-emb-ai
```

### 3. Install the required dependencies

```bash
python3 -m pip install flask requests
```

### 4. Run the application

```bash
python3 server.py
```

The Flask development server starts on port 5000.

Open the application in your browser at:

```text
http://localhost:5000
```

## Running the Unit Tests

The project includes automated unit tests covering all five emotion categories.

Run the tests with:

```bash
python3 test_emotion_detection.py
```

The test suite verifies that the application correctly identifies the dominant emotion for representative statements.

**Test result:**

```text
.....
----------------------------------------------------------------------
Ran 5 tests

OK
```

## Static Code Analysis

Pylint was used to evaluate the Flask application code.

Run:

```bash
python3 -m pylint server.py
```

**Final result:**

```text
Your code has been rated at 10.00/10
```

## Error Handling

The application includes handling for HTTP 400 responses from the Watson NLP service.

When the service rejects the submitted text, the emotion detection function returns `None` values for the emotion scores and dominant emotion.

The Flask application checks this response and displays:

```text
Invalid text! Please try again!
```

This prevents the application from attempting to display emotion scores when the service cannot process the submitted input.

## What I Learned

Through this project, I gained practical experience with:

- Integrating external AI services into Python applications.
- Sending HTTP requests and processing JSON responses.
- Organizing Python code into reusable packages and modules.
- Building a web application using Flask.
- Connecting browser-side JavaScript with a Python backend.
- Writing automated unit tests with Python's `unittest` framework.
- Implementing error handling for external service responses.
- Applying static code analysis to improve code quality.

The project provided an opportunity to connect several software development concepts into one working application.

## Project Repository

**GitHub:**  
https://github.com/cromero0126/oaqjp-final-project-emb-ai

---

*Developed as part of the IBM Emotion Detection Final Project on Coursera.*
