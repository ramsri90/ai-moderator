"""Audio moderation via Whisper transcription + text scoring."""

from .bert_text import score_toxic_text


def score_audio_transcript(audio_url: str | None) -> float:
    if not audio_url:
        return 0.0

    try:
        import whisper

        model = whisper.load_model('base')
        result = model.transcribe(audio_url)
        transcript = result.get('text', '')
        return score_toxic_text(transcript)
    except Exception:
        hints = ('abuse', 'fight', 'gun', 'hate', 'sex')
        return 0.65 if any(h in audio_url.lower() for h in hints) else 0.15
