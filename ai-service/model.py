import re
import os
import joblib
import tldextract
import numpy as np

from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler


MODEL_PATH = "models/phishguard_model.joblib"
SCALER_PATH = "models/phishguard_scaler.joblib"


def _count_digits(url: str) -> int:
    return sum(c.isdigit() for c in url)


def _count_special_chars(url: str) -> int:
    return sum(c in r"!@#$%^&*()_+-=[]{}|;':\",.<>/?`~" for c in url)


def _has_ip_address(url: str) -> int:
    # very simple ip pattern check
    ip_pattern = r"(?:\d{1,3}\.){3}\d{1,3}"
    return int(bool(re.search(ip_pattern, url)))


def _count_suspicious_words(url: str) -> int:
    suspicious_keywords = [
        "login", "secure", "update", "verify", "free",
        "bonus", "win", "gift", "prize", "confirm", "account"
    ]
    lower = url.lower()
    return sum(1 for word in suspicious_keywords if word in lower)


def _get_tld_features(url: str):
    ext = tldextract.extract(url)
    domain = ext.domain or ""
    suffix = ext.suffix or ""
    subdomain = ext.subdomain or ""
    return domain, suffix, subdomain


def extract_features(url: str) -> np.ndarray:
    """
    Convert URL string into numeric feature vector for ML model.
    Must be identical in training and inference.
    """
    url = url.strip()

    length = len(url)
    num_digits = _count_digits(url)
    num_special = _count_special_chars(url)
    has_at = int("@" in url)
    has_hyphen = int("-" in url)
    has_ip = _has_ip_address(url)
    num_suspicious_words = _count_suspicious_words(url)
    num_dots = url.count(".")

    domain, suffix, subdomain = _get_tld_features(url)
    domain_len = len(domain)
    subdomain_len = len(subdomain)

    # very basic HTTPS flag
    uses_https = int(url.startswith("https://"))

    features = np.array([
        length,
        num_digits,
        num_special,
        num_dots,
        has_at,
        has_hyphen,
        has_ip,
        num_suspicious_words,
        domain_len,
        subdomain_len,
        uses_https,
    ], dtype=float)

    return features.reshape(1, -1)


def load_model():
    """
    Load model and scaler from disk.
    Returns (model, scaler) or (None, None) if missing.
    """
    if not os.path.exists(MODEL_PATH) or not os.path.exists(SCALER_PATH):
        print("⚠️ ML model files not found. Using mock prediction.")
        return None, None

    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
    print("✅ ML model and scaler loaded successfully.")
    return model, scaler


# Whitelist of known safe domains
SAFE_DOMAINS = {
    'youtube', 'google', 'github', 'microsoft', 'apple',
    'amazon', 'facebook', 'twitter', 'linkedin', 'instagram',
    'reddit', 'stackoverflow', 'wikipedia', 'netflix', 'spotify',
    'paypal', 'stripe', 'shopify', 'wordpress', 'cloudflare',
    'mozilla', 'adobe', 'oracle', 'ibm', 'intel',
    'nvidia', 'amd', 'tesla', 'uber', 'airbnb'
}


def _is_whitelisted_domain(url: str) -> bool:
    """Check if URL belongs to a known safe domain."""
    try:
        domain, _, _ = _get_tld_features(url)
        return domain.lower() in SAFE_DOMAINS
    except:
        return False


def predict_url(url: str, model, scaler):
    """
    Predict phishing risk for a URL using trained ML model.
    Returns:
        risk_level: str
        score: int [0-100]
        explanation: str
    """
    # Check whitelist first
    if _is_whitelisted_domain(url):
        return {
            "riskLevel": "safe",
            "score": 5,
            "explanation": "Model: URL is from a known trusted domain (whitelisted).",
        }

    features = extract_features(url)

    if scaler is not None:
        features = scaler.transform(features)

    # Get probabilities - need to check model's class order
    prob = model.predict_proba(features)[0]
    
    # Get class labels to determine which index is phishing
    # sklearn typically orders classes: [0, 1] where 0=safe, 1=phishing
    # But we should check the actual model classes to be safe
    classes = model.classes_
    
    # Find the index for phishing class (label=1)
    # In binary classification, classes are usually [0, 1] where 0=safe, 1=phishing
    phishing_class_idx = None
    for i, class_label in enumerate(classes):
        if class_label == 1:  # phishing class
            phishing_class_idx = i
            break
    
    # If we found the phishing class index, use it; otherwise use index 1 as fallback
    if phishing_class_idx is not None:
        phishing_prob = float(prob[phishing_class_idx])
    else:
        # Fallback: assume last class or index 1 is phishing
        phishing_prob = float(prob[-1]) if len(prob) > 0 else 0.0

    score = int(round(phishing_prob * 100))
    
    # Adjust score: if model predicts very high probability but URL looks legitimate,
    # reduce the score (model might be overconfident)
    # This is a safety mechanism for edge cases
    if score > 80:
        # Double-check: if URL has HTTPS and no suspicious patterns, reduce score slightly
        if url.startswith("https://") and not _count_suspicious_words(url) and not _has_ip_address(url):
            score = max(60, score - 15)  # Cap reduction to prevent false negatives

    if score < 20:
        risk_level = "safe"
        explanation = "Model: URL appears safe."
    elif score < 40:
        risk_level = "low"
        explanation = "Model: Low risk indicators detected."
    elif score < 60:
        risk_level = "medium"
        explanation = "Model: Moderate phishing indicators found."
    elif score < 80:
        risk_level = "high"
        explanation = "Model: High probability of phishing."
    else:
        risk_level = "critical"
        explanation = "Model: Critical phishing risk detected."

    return {
        "riskLevel": risk_level,
        "score": score,
        "explanation": explanation,
    }
