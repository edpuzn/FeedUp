from typing import List, Dict, Any
from app.schemas import RiskAssessment, Anomaly, AnalysisResult

class ScoringService:
    def calculate_risk_score(self, analysis_result: AnalysisResult, anomalies: List[Anomaly], total_reviews: int) -> RiskAssessment:
        reliability = 100.0
        risk_factors = []
        
        # 1. Anomaly Impact
        if anomalies:
            # Deduct points for every anomaly found
            penalty = len(anomalies) * 10 
            reliability -= penalty
            risk_factors.append(f"{len(anomalies)} anomalies detected (High impact)")
            
        # 2. Sentiment Impact
        if analysis_result.sentiment_label == "Negative":
            reliability -= 20
            risk_factors.append("Overall negative sentiment detected")
        elif analysis_result.sentiment_label == "Neutral":
             reliability -= 5
        
        # Clamp reliability
        reliability = max(0.0, min(100.0, reliability))
        
        # Risk Score (0 to 10), inverse of reliability relative to 10
        # If reliability is 100, risk is 0. If reliability is 0, risk is 10.
        risk_score = (100.0 - reliability) / 10.0
        
        return RiskAssessment(
            reliability_score=reliability,
            risk_score=risk_score,
            risk_factors=risk_factors,
            summary="Risk calculation complete." 
        )
