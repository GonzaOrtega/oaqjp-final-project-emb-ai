import json

import requests


def emotion_detector(text_to_analyze):
    """Return Watson emotion scores and the highest-scoring emotion."""
    url = (
        "https://sn-watson-emotion.labs.skills.network/v1/"
        "watson.runtime.nlp.v1/NlpService/EmotionPredict"
    )
    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }
    payload = {"raw_document": {"text": text_to_analyze}}
    response = requests.post(url, headers=headers, json=payload, timeout=30)
    prediction = json.loads(response.text)["emotionPredictions"][0]["emotion"]
    emotions = ("anger", "disgust", "fear", "joy", "sadness")
    scores = {emotion: prediction[emotion] for emotion in emotions}
    dominant_emotion = max(scores, key=scores.__getitem__)
    return {**scores, "dominant_emotion": dominant_emotion}
