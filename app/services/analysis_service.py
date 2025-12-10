from typing import List
from textblob import TextBlob
from app.schemas import Review, AnalysisResult, Topic
from collections import Counter
import re

class AnalysisService:
    def analyze_reviews(self, reviews: List[Review]) -> AnalysisResult:
        # 1. Sentiment Analysis
        combined_text = " ".join([r.text for r in reviews])
        blob = TextBlob(combined_text)
        sentiment_score = blob.sentiment.polarity
        
        if sentiment_score > 0.1:
            sentiment_label = "Positive"
        elif sentiment_score < -0.1:
            sentiment_label = "Negative"
        else:
            sentiment_label = "Neutral"

        # 2. Simple Topic Extraction (Stub/Heuristic for now)
        # In a real scenario, this would use BERTopic/LDA
        # Here we just find common nouns as a placeholder
        topics = self._extract_simple_topics(combined_text)

        return AnalysisResult(
            sentiment_score=sentiment_score,
            sentiment_label=sentiment_label,
            topics=topics
        )

    def _extract_simple_topics(self, text: str) -> List[Topic]:
        # Very basic frequency analysis of nouns
        blob = TextBlob(text)
        nouns = blob.noun_phrases
        counts = Counter(nouns)
        
        sorted_nouns = counts.most_common(5)
        
        topics = []
        for i, (noun, count) in enumerate(sorted_nouns):
            topics.append(Topic(
                id=i, 
                name=noun, 
                keywords=[noun]
            ))
            
        return topics
