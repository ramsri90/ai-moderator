"""NSFW detection wrapper with graceful fallback."""


def score_nsfw_image(image_url: str | None) -> float:
    if not image_url:
        return 0.0

    try:
        from nudenet import NudeDetector

        detector = NudeDetector()
        detections = detector.detect(image_url)
        if not detections:
            return 0.0
        max_score = max(float(item.get('score', 0.0)) for item in detections)
        return max(0.0, min(1.0, max_score))
    except Exception:
        hot_terms = ('nsfw', 'adult', 'explicit', 'nude')
        return 0.75 if any(term in image_url.lower() for term in hot_terms) else 0.1
