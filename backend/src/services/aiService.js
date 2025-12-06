/**
 * AI Service
 * Calls the Python FastAPI service for ML-based phishing detection
 */

const AI_SERVICE_URL = process.env.AI_SERVICE_URL || 'http://localhost:8000';
const REQUEST_TIMEOUT = 10000; // 10 seconds

/**
 * Create an AbortController with timeout
 */
function createTimeoutController(timeoutMs) {
  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), timeoutMs);
  return { controller, timeoutId };
}

/**
 * Call the Python AI service to predict URL phishing risk
 */
export const callAiModel = async (url) => {
  try {
    const { controller, timeoutId } = createTimeoutController(REQUEST_TIMEOUT);
    
    const response = await fetch(`${AI_SERVICE_URL}/predict`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ url }),
      signal: controller.signal
    });
    
    clearTimeout(timeoutId);
    
    if (!response.ok) {
      const errorText = await response.text();
      throw new Error(`AI service error: ${response.status} - ${errorText}`);
    }
    
    const data = await response.json();
    
    // Validate response structure
    if (!data.riskLevel || typeof data.score !== 'number' || !data.explanation) {
      throw new Error('Invalid response format from AI service');
    }
    
    return {
      riskLevel: data.riskLevel,
      score: data.score,
      explanation: data.explanation
    };
  } catch (error) {
    if (error.name === 'AbortError') {
      console.error('AI Service timeout:', error.message);
      throw new Error('AI service request timed out');
    }
    
    console.error('AI Service error:', error.message);
    
    // Fallback to mock if service is unavailable (for development)
    if (error.message.includes('fetch failed') || error.message.includes('ECONNREFUSED')) {
      console.warn('⚠️ AI service unavailable, falling back to mock prediction');
      return generateMockPrediction(url);
    }
    
    throw error;
  }
};

/**
 * Mock prediction fallback (used when AI service is unavailable)
 */
function generateMockPrediction(url) {
  const suspicious_keywords = ['free', 'win', 'prize', 'verify', 'urgent', 'login', 'secure'];
  const has_suspicious = suspicious_keywords.some(keyword => url.toLowerCase().includes(keyword));
  const has_ip = /^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}/.test(url.replace(/^https?:\/\//, ''));
  
  let score;
  if (has_suspicious || has_ip) {
    score = Math.floor(Math.random() * 30) + 65; // 65-95
  } else {
    score = Math.floor(Math.random() * 45) + 5; // 5-50
  }
  
  let riskLevel;
  let explanation;
  
  if (score < 20) {
    riskLevel = 'safe';
    explanation = 'Mock: URL appears safe (AI service unavailable)';
  } else if (score < 40) {
    riskLevel = 'low';
    explanation = 'Mock: Low risk indicators (AI service unavailable)';
  } else if (score < 60) {
    riskLevel = 'medium';
    explanation = 'Mock: Moderate risk (AI service unavailable)';
  } else if (score < 80) {
    riskLevel = 'high';
    explanation = 'Mock: High risk (AI service unavailable)';
  } else {
    riskLevel = 'critical';
    explanation = 'Mock: Critical risk (AI service unavailable)';
  }
  
  return {
    riskLevel,
    score,
    explanation
  };
}
