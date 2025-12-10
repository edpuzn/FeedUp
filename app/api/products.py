from fastapi import APIRouter, HTTPException, Depends
from typing import List, Dict, Any
from sqlalchemy.orm import Session
from app.schemas import Product, Review, FullAnalysisResponse
# from app.db import PRODUCTS, REVIEWS # No longer needed directly
from app.database import get_db
from app.models import Product as DBProduct, Review as DBReview
from app.services.analysis_service import AnalysisService
from app.services.anomaly_service import AnomalyService
from app.services.llm_service import LLMService
from app.services.scoring_service import ScoringService

router = APIRouter()

analysis_service = AnalysisService()
anomaly_service = AnomalyService()
llm_service = LLMService()
scoring_service = ScoringService()

@router.get("/products", response_model=List[Product])
def get_products(db: Session = Depends(get_db)):
    products = db.query(DBProduct).all()
    return products

@router.get("/products/{product_id}", response_model=Product)
def get_product(product_id: str, db: Session = Depends(get_db)):
    product = db.query(DBProduct).filter(DBProduct.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.get("/products/{product_id}/reviews", response_model=List[Review])
def get_product_reviews(product_id: str, db: Session = Depends(get_db)):
    reviews = db.query(DBReview).filter(DBReview.product_id == product_id).all()
    return reviews

from app.schemas import ReviewCreate
import uuid
import datetime

@router.post("/products/{product_id}/reviews", response_model=Review)
def create_review(product_id: str, review: ReviewCreate, db: Session = Depends(get_db)):
    # Verify product exists
    product = db.query(DBProduct).filter(DBProduct.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    new_review = DBReview(
        id=str(uuid.uuid4()),
        text=review.text,
        rating=review.rating,
        user_id=review.user_id,
        product_id=product_id,
        timestamp=datetime.datetime.now().isoformat()
    )
    db.add(new_review)
    db.commit()
    db.refresh(new_review)
    return new_review

@router.get("/products/{product_id}/analysis", response_model=FullAnalysisResponse)
def analyze_product_reviews(product_id: str, db: Session = Depends(get_db)):
    # Fetch reviews from DB
    db_reviews = db.query(DBReview).filter(DBReview.product_id == product_id).all()
    
    # Convert DB models to Pydantic schemas for the service
    reviews = [
        Review(
            id=r.id, 
            text=r.text, 
            rating=r.rating, 
            user_id=r.user_id, 
            product_id=r.product_id, 
            timestamp=r.timestamp
        ) for r in db_reviews
    ]

    if not reviews:
        # Check if product exists to distinguish 404 vs empty
        if not db.query(DBProduct).filter(DBProduct.id == product_id).first():
             raise HTTPException(status_code=404, detail="Product not found")
        # For analysis, empty reviews is a valid state but can't analyze much.
        # Let's start with basic empty result or error.
        raise HTTPException(status_code=404, detail="No reviews found for this product")
    
    # Reuse the same pipeline logic
    analysis_result = analysis_service.analyze_reviews(reviews)
    anomalies = anomaly_service.detect_anomalies(reviews)
    ai_result = llm_service.generate_summary(analysis_result.dict(), anomalies)
    risk_assessment = scoring_service.calculate_risk_score(analysis_result, anomalies, len(reviews))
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
