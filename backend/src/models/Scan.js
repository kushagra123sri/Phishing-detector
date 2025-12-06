/**
 * Scan Model
 * 
 * TODO: MongoDB Atlas Integration
 * 1. Uncomment mongoose import when db.js is configured
 * 2. Define the Scan schema with the following fields:
 *    - url: String (required)
 *    - riskLevel: String (enum: ['safe', 'low', 'medium', 'high', 'critical'])
 *    - score: Number (0-100)
 *    - isSafe: Boolean
 *    - timestamp: Date (default: Date.now)
 *    - aiPrediction: Object (contains model details)
 * 3. Export the Scan model
 */

// TODO: Uncomment when MongoDB Atlas is configured
// import mongoose from 'mongoose';
// 
// const scanSchema = new mongoose.Schema({
//   url: {
//     type: String,
//     required: true,
//     trim: true
//   },
//   riskLevel: {
//     type: String,
//     enum: ['safe', 'low', 'medium', 'high', 'critical'],
//     required: true
//   },
//   score: {
//     type: Number,
//     required: true,
//     min: 0,
//     max: 100
//   },
//   isSafe: {
//     type: Boolean,
//     required: true
//   },
//   timestamp: {
//     type: Date,
//     default: Date.now
//   },
//   aiPrediction: {
//     modelVersion: String,
//     confidence: Number,
//     features: Object
//   }
// }, {
//   timestamps: true
// });
// 
// export default mongoose.model('Scan', scanSchema);

// Placeholder for now
export default null;

