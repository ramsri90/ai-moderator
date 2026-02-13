from flask import Flask, jsonify, request

from models.bert_text import score_toxic_text
from models.nsfw_image import score_nsfw_image
from models.whisper_audio import score_audio_transcript
from models.risk_tree import DecisionRiskScorer

app = Flask(__name__)
scorer = DecisionRiskScorer()


@app.get('/health')
def health():
    return jsonify({'status': 'ok'})


@app.post('/analyzeActivity')
def analyze_activity():
    payload = request.get_json(force=True)

    text_score = score_toxic_text(payload.get('text', ''))
    image_score = score_nsfw_image(payload.get('image_url'))
    audio_score = score_audio_transcript(payload.get('audio_url'))
    usage_score = min(float(payload.get('screen_time_minutes', 0)) / 240.0, 1.0)

    risk_score = scorer.predict_risk(
        text_score=text_score,
        image_score=image_score,
        audio_score=audio_score,
        usage_score=usage_score,
    )

    threshold = float(payload.get('threshold', 0.65))
    unsafe = risk_score >= threshold

    return jsonify(
        {
            'classification': 'unsafe' if unsafe else 'safe',
            'risk_score': round(risk_score, 4),
            'components': {
                'text': round(text_score, 4),
                'image': round(image_score, 4),
                'audio': round(audio_score, 4),
                'usage': round(usage_score, 4),
            },
            'threshold': threshold,
            'alert_required': unsafe,
        }
    )


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)
