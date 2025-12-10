from fastapi import APIRouter, HTTPException
from typing import List
from app.schemas import AnalyzeRequest, FullAnalysisResponse, Review
from app.services.analysis_service import AnalysisService
from app.services.anomaly_service import AnomalyService
from app.services.llm_service import LLMService
from app.services.scoring_service import ScoringService

router = APIRouter()

analysis_service = AnalysisService()
anomaly_service = AnomalyService()
llm_service = LLMService()
scoring_service = ScoringService()

@router.post("/analyze", response_model=FullAnalysisResponse)
async def analyze_reviews(request: AnalyzeRequest):
    reviews = request.reviews
    if not reviews:
        raise HTTPException(status_code=400, detail="No reviews provided")

    # 1. Analyze Core Metrics (Sentiment, Topics)
    analysis_result = analysis_service.analyze_reviews(reviews)
    
    # 2. Detect Anomalies
    anomalies = anomaly_service.detect_anomalies(reviews)
    
    # 3. Calculate Risk Score
    risk_assessment = scoring_service.calculate_risk_score(analysis_result, anomalies, len(reviews))
    
    # 4. Generate AI Summary and Insights
    # We pass the calculated objects to help the LLM (or mock) generate the text
    ai_result = llm_service.generate_summary(analysis_result.dict(), anomalies)
    summary = ai_result.get("summary", "")
    insights = ai_result.get("key_insights", [])
    ai_risk = ai_result.get("risk_score")
    ai_pos_ratio = ai_result.get("positive_ratio")
    
    from app.schemas import ComprehensiveAnalysis
    comp_analysis = ComprehensiveAnalysis(
        sentiment_analysis=ai_result.get("sentiment_analysis", "N/A"),
        topic_modeling=ai_result.get("topic_modeling", "N/A"),
        problem_frequency=ai_result.get("problem_frequency", "N/A"),
        anomaly_detection=ai_result.get("anomaly_detection", "N/A"),
        user_credibility=ai_result.get("user_credibility", "N/A"),
        time_series_analysis=ai_result.get("time_series_analysis", "N/A"),
        rating_distribution=ai_result.get("rating_distribution", "N/A"),
        consistency_check=ai_result.get("consistency_check", "N/A"),
        attribute_extraction=ai_result.get("attribute_extraction", "N/A"),
        user_segmentation=ai_result.get("user_segmentation", "N/A"),
        risk_scoring=ai_result.get("risk_scoring", "N/A"),
        motivation_analysis=ai_result.get("motivation_analysis", "N/A"),
        final_summary=ai_result.get("final_summary", "N/A")
    )

    return FullAnalysisResponse(
        analysis=analysis_result,
        anomalies=anomalies,
        risk_assessment=risk_assessment,
        ai_summary=summary,
        key_insights=insights,
        ai_risk_score=ai_risk,
        ai_positive_ratio=ai_pos_ratio,
        comprehensive_analysis=comp_analysis
    )
