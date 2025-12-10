from typing import List
from app.schemas import Review, Anomaly

class AnomalyService:
    def detect_anomalies(self, reviews: List[Review]) -> List[Anomaly]:
        anomalies = []
        
        # 1. Check for duplicate content (simple heuristic)
        seen_texts = {}
        for review in reviews:
            if review.text in seen_texts:
                anomalies.append(Anomaly(
                    review_id=review.id,
                    reason="Duplicate review content detected",
                    confidence=1.0
                ))
            else:
                seen_texts[review.text] = review.id

        # 2. Check for extreme length deviations (too short/long)
        # This is just a heuristic example
        lengths = [len(r.text) for r in reviews]
        if lengths:
            avg_len = sum(lengths) / len(lengths)
            for review in reviews:
                if len(review.text) < 5: # Extremely short
                     anomalies.append(Anomaly(
                        review_id=review.id,
                        reason="Review text extremely short",
                        confidence=0.8
                    ))

        return anomalies
