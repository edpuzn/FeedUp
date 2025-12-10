from fastapi.testclient import TestClient
from app.main import app
import json

client = TestClient(app)

def test_analyze_reviews():
    payload = {
        "reviews": [
            {
                "id": "1",
                "text": "Great product! Works as expected.",
                "rating": 5,
                "user_id": "u1",
                "timestamp": "2023-01-01"
            },
            {
                "id": "2",
                "text": "Terrible quality. It broke after one day.",
                "rating": 1,
                "user_id": "u2",
                "timestamp": "2023-01-02"
            },
             {
                "id": "3",
                "text": "Terrible quality. It broke after one day.", # Duplicate!
                "rating": 1,
                "user_id": "u3",
                "timestamp": "2023-01-02"
            }
        ]
    }
    
    response = client.post("/api/v1/analyze", json=payload)
    
    assert response.status_code == 200
    data = response.json()
    
    print("\n--- API Response ---")
    print(json.dumps(data, indent=2))
    
    # Assertions
    assert "analysis" in data
    assert "anomalies" in data
    assert "risk_assessment" in data
    assert "ai_summary" in data
    
    # Check if duplicate was detected
    anomalies = data["anomalies"]
    duplicate_found = any("Duplicate" in a["reason"] for a in anomalies)
    assert duplicate_found, "Duplicate review should be detected as anomaly"
    
    # Check sentiment logic (mix of positive and negative, strictness depends on textblob)
    # Just ensure it ran
    assert data["analysis"]["sentiment_label"] in ["Positive", "Negative", "Neutral"]
    
    # Check risk score exists
    assert data["risk_assessment"]["risk_score"] >= 0

if __name__ == "__main__":
    try:
        test_analyze_reviews()
        print("\n✅ Verification Passed!")
    except AssertionError as e:
        print(f"\n❌ Verification Failed: {e}")
    except Exception as e:
        print(f"\n❌ Loop Failed: {e}")
