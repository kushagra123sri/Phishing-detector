import { callAiModel } from "../services/aiService.js";

export async function scanUrl(req, res) {
  try {
    const { url } = req.body;

    if (!url) {
      return res.status(400).json({ error: 'URL is required' });
    }

    // Validate URL format
    try {
      new URL(url);
    } catch (error) {
      return res.status(400).json({ error: 'Invalid URL format' });
    }

    // Call Python AI service for real ML predictions
    const aiResult = await callAiModel(url);

    const scanResult = {
      id: `scan-${Date.now()}`,
      url,
      riskLevel: aiResult.riskLevel,
      score: aiResult.score,
      explanation: aiResult.explanation, // Include explanation from AI service
      isSafe: aiResult.riskLevel === 'safe' || aiResult.riskLevel === 'low',
      timestamp: new Date().toISOString(),
      aiPrediction: {
        modelVersion: aiResult.explanation.includes('Mock') ? 'mock-v1.0.0' : 'phishguard-v1.0.0',
        confidence: aiResult.score / 100
      }
    };

    // TODO: Save to MongoDB Atlas when configured
    // const savedScan = await Scan.create(scanResult);
    // return res.status(201).json(savedScan);

    // Mock response for now
    res.status(201).json(scanResult);
  } catch (error) {
    console.error('Scan URL error:', error);
    res.status(500).json({ error: 'Internal server error' });
  }
}

export async function getRecentScans(req, res) {
  try {
    const limit = parseInt(req.query.limit) || 10;

    // TODO: Fetch from MongoDB Atlas when configured
    // const scans = await Scan.find()
    //   .sort({ timestamp: -1 })
    //   .limit(limit)
    //   .lean();

    // Mock data for now
    const mockScans = [
      {
        id: 'scan-1',
        url: 'https://example.com',
        riskLevel: 'safe',
        score: 15,
        isSafe: true,
        timestamp: new Date(Date.now() - 3600000).toISOString(),
        aiPrediction: { modelVersion: 'mock-v1.0.0', confidence: 0.92 }
      },
      {
        id: 'scan-2',
        url: 'https://suspicious-site.com',
        riskLevel: 'high',
        score: 75,
        isSafe: false,
        timestamp: new Date(Date.now() - 7200000).toISOString(),
        aiPrediction: { modelVersion: 'mock-v1.0.0', confidence: 0.88 }
      },
      {
        id: 'scan-3',
        url: 'https://another-site.org',
        riskLevel: 'low',
        score: 25,
        isSafe: true,
        timestamp: new Date(Date.now() - 10800000).toISOString(),
        aiPrediction: { modelVersion: 'mock-v1.0.0', confidence: 0.85 }
      }
    ];

    res.json(mockScans.slice(0, limit));
  } catch (error) {
    console.error('Get recent scans error:', error);
    res.status(500).json({ error: 'Internal server error' });
  }
}

export async function getDashboardStats(req, res) {
  try {
    // TODO: Aggregate from MongoDB Atlas when configured
    // const totalScans = await Scan.countDocuments();
    // const safeScans = await Scan.countDocuments({ isSafe: true });
    // const unsafeScans = await Scan.countDocuments({ isSafe: false });
    // const avgScore = await Scan.aggregate([
    //   { $group: { _id: null, avgScore: { $avg: '$score' } } }
    // ]);

    // Mock data for now
    const mockStats = {
      totalScans: 1250,
      safeScans: 890,
      unsafeScans: 360,
      averageScore: 42.5,
      riskDistribution: {
        safe: 712,
        low: 178,
        medium: 180,
        high: 140,
        critical: 40
      },
      recentActivity: {
        last24Hours: 45,
        last7Days: 280,
        last30Days: 850
      }
    };

    res.json(mockStats);
  } catch (error) {
    console.error('Get dashboard stats error:', error);
    res.status(500).json({ error: 'Internal server error' });
  }
}
