"""Text moderation using a transformer pipeline when available, with safe fallback."""

from functools import lru_cache


@lru_cache(maxsize=1)
def _pipeline():
    try:
        from transformers import pipeline

        return pipeline('text-classification', model='unitary/toxic-bert')
    except Exception:
        return None


def score_toxic_text(text: str) -> float:
    if not text:
        return 0.0

    predictor = _pipeline()
    if predictor is None:
        keywords = {'hate', 'kill', 'porn', 'nude', 'abuse', 'violent'}
        score = sum(word in text.lower() for word in keywords) / len(keywords)
        return min(max(score * 2, 0.0), 1.0)

    result = predictor(text[:512])[0]
    label = result.get('label', '').lower()
    raw_score = float(result.get('score', 0.0))
    return raw_score if 'toxic' in label else 1 - raw_score
