"""Decision tree inspired risk fusion for multimodal moderation signals."""

from dataclasses import dataclass


@dataclass
class DecisionRiskScorer:
    alpha: float = 0.35
    beta: float = 0.3
    gamma: float = 0.2
    delta: float = 0.15

    def predict_risk(
        self,
        text_score: float,
        image_score: float,
        audio_score: float,
        usage_score: float,
    ) -> float:
        weighted = (
            self.alpha * text_score
            + self.beta * image_score
            + self.gamma * audio_score
            + self.delta * usage_score
        )

        # Decision-tree style gating rules
        if image_score > 0.9:
            return max(weighted, 0.9)
        if text_score > 0.8 and audio_score > 0.6:
            return max(weighted, 0.85)
        if usage_score > 0.9 and max(text_score, image_score, audio_score) > 0.4:
            return max(weighted, 0.75)
        return min(max(weighted, 0.0), 1.0)
