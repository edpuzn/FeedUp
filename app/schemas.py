from pydantic import BaseModel, Field
from typing import List, Optional, Dict

class ReviewCreate(BaseModel):
    text: str
    rating: int
    user_id: str = "Anonymous"

class Review(BaseModel):
    id: str
    text: str
    rating: int
    user_id: Optional[str] = None
    product_id: Optional[str] = None
    timestamp: Optional[str] = None

class Product(BaseModel):
    id: str
    name: str
    description: str
    price: float
    image_url: str
    category: str

class Topic(BaseModel):
    id: int
    name: str
    keywords: List[str]

class AnalysisResult(BaseModel):
    sentiment_score: float
    sentiment_label: str
    topics: List[Topic]

class Anomaly(BaseModel):
    review_id: str
    reason: str
    confidence: float

class RiskAssessment(BaseModel):
    reliability_score: float # 0 to 100 or 0 to 10
    risk_score: float # 0 to 10
class AnalyzeRequest(BaseModel):
    reviews: List[Review]

class KeyInsight(BaseModel):
    issue: str
    count: int
    sentiment: str  # "Negative" or "Positive"

class ComprehensiveAnalysis(BaseModel):
    sentiment_analysis: str
    topic_modeling: str
    problem_frequency: str
    anomaly_detection: str
    user_credibility: str
    time_series_analysis: str
    rating_distribution: str
    consistency_check: str
    attribute_extraction: str
    user_segmentation: str
    risk_scoring: str
    motivation_analysis: str
    final_summary: str

class FullAnalysisResponse(BaseModel):
    analysis: AnalysisResult
    anomalies: List[Anomaly]
    risk_assessment: RiskAssessment
    # Legacy fields (optional or derived from comprehensive)
    ai_summary: str
    key_insights: List[KeyInsight] = []
    ai_risk_score: Optional[float] = None
    ai_positive_ratio: Optional[int] = None
    
    comprehensive_analysis: Optional[ComprehensiveAnalysis] = None
