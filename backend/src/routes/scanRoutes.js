import express from 'express';
import { scanUrl, getRecentScans, getDashboardStats } from '../controllers/scanController.js';

const router = express.Router();

// POST /api/scan-url
router.post('/scan-url', scanUrl);

// GET /api/recent-scans
router.get('/recent-scans', getRecentScans);

// GET /api/dashboard-stats
router.get('/dashboard-stats', getDashboardStats);

export default router;

