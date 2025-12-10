
import os
import sys

# Add the current directory to sys.path so we can import app modules
sys.path.append(os.getcwd())

from app.services.llm_service import LLMService

def test_deepseek_connection():
    print("Testing DeepSeek Integration...")
    
    # Check for API Key
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        print("WARNING: DEEPSEEK_API_KEY is not set. The service will use fallback logic/mock.")
    else:
        print(f"API Key found: {api_key[:4]}...")

    service = LLMService()
    
    # Mock Analysis Data
    analysis_result = {
        "sentiment_label": "Positive",
        "topics": [{"name": "battery life"}, {"name": "sound quality"}]
    }
    anomalies = []
    
    print("\n--- Generating Summary ---")
    try:
        summary = service.generate_summary(analysis_result, anomalies)
        print("Success! Summary generated:")
        print(f"'{summary}'")
    except Exception as e:
        print(f"FAILED: {e}")

if __name__ == "__main__":
    test_deepseek_connection()
