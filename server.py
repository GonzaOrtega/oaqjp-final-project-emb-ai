"""Serve the emotion detection web application."""

from flask import Flask, render_template, request

from EmotionDetection import emotion_detector

app = Flask(__name__)


@app.get("/")
def index():
    """Render the emotion detection form."""
    return render_template("index.html")


@app.get("/emotionDetector")
def detect_emotion():
    """Return formatted emotion scores or an error message for invalid text."""
    scores = emotion_detector(request.args.get("textToAnalyze", ""))
    if scores["dominant_emotion"] is None:
        return "Invalid text! Please try again!"
    return (
        f"For the given statement, the system response is 'anger': {scores['anger']}, "
        f"'disgust': {scores['disgust']}, 'fear': {scores['fear']}, "
        f"'joy': {scores['joy']} and 'sadness': {scores['sadness']}. "
        f"The dominant emotion is {scores['dominant_emotion']}."
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
