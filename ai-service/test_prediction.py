"""
Test script to debug model predictions
Run this to see what the model predicts for various URLs
"""

from model import load_model, predict_url

# Load model
print("Loading model...")
model, scaler = load_model()

if model is None or scaler is None:
    print("❌ Model not loaded. Make sure model files exist.")
    exit(1)

# Test URLs
test_urls = [
    "https://www.youtube.com/",
    "https://www.google.com",
    "https://github.com",
    "https://example.com",
    "https://free-iphone-winner.com/verify",
    "https://secure-bank-login.xyz/update",
    "https://192.168.1.1/login",
]

print("\n" + "="*60)
print("Testing Model Predictions")
print("="*60 + "\n")

for url in test_urls:
    result = predict_url(url, model, scaler)
    print(f"URL: {url}")
    print(f"  Risk Level: {result['riskLevel']}")
    print(f"  Score: {result['score']}/100")
    print(f"  Explanation: {result['explanation']}")
    print()

