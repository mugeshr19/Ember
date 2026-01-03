# 🚀 EMBER MongoDB Deployment Guide

## Updated Architecture
- **Frontend**: Vue.js 3 (Vercel)
- **Backend**: FastAPI with MongoDB (Vercel)
- **Auth**: Firebase Authentication
- **Database**: MongoDB Atlas (your cluster)
- **AI**: Gemini API

## Quick Deploy Steps

### 1. Backend Deployment
```bash
cd backend-fastapi
vercel --prod
```

**Environment Variables in Vercel:**
- `GEMINI_API_KEY` = `AIzaSyA9BZlHdIZ6ihdpx-A2uxgAhVV8N7P1t8Y`
- `MONGODB_URL` = `mongodb+srv://mugeshr1906_db_user:mask2004@cluster0.9n1st5n.mongodb.net/?appName=Cluster0`

### 2. Frontend Deployment
```bash
cd frontend-vue
npm run build
vercel --prod
```

**Environment Variables in Vercel:**
- `VITE_API_URL` = `https://your-backend-url.vercel.app`

### 3. Firebase Auth Setup
- Create Firebase project for authentication only
- Enable Email/Password authentication
- Update `src/services/firebase.js` with your config

## Database Collections (Auto-created)
- `profiles` - User profile data
- `memories` - Emotional memories and tracking
- `chats` - Chat history
- `feedback` - User ratings

## API Endpoints
- `POST /profile` - Create user profile
- `GET /profile/{user_id}` - Get user profile
- `POST /memory` - Save memory
- `GET /memories/{user_id}` - Get user memories
- `POST /chat` - Chat with EMBER
- `POST /sentiment` - Analyze sentiment
- `POST /soothing` - Get soothing content

**EMBER now uses your MongoDB cluster for all user data storage while keeping Firebase for authentication only.**