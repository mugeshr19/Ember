# 🚀 EMBER Deployment Guide

## Quick Deploy to Vercel (Free Tier)

### Prerequisites
- GitHub account
- Vercel account (free)
- Firebase project
- Gemini API key: `AIzaSyA9BZlHdIZ6ihdpx-A2uxgAhVV8N7P1t8Y`

### Step 1: Firebase Setup

1. **Create Firebase Project**
```bash
# Install Firebase CLI
npm install -g firebase-tools

# Login to Firebase
firebase login

# Initialize project
cd firebase-config
firebase init
```

2. **Configure Firebase**
- Enable Authentication (Email/Password)
- Create Firestore database
- Deploy security rules:
```bash
firebase deploy --only firestore:rules
```

3. **Get Firebase Config**
- Go to Project Settings → General → Your apps
- Copy config object for frontend

### Step 2: Frontend Deployment

1. **Prepare Frontend**
```bash
cd frontend-vue
npm install
```

2. **Update Firebase Config**
Edit `src/services/firebase.js` with your Firebase config:
```javascript
const firebaseConfig = {
  apiKey: "your-actual-api-key",
  authDomain: "your-project.firebaseapp.com",
  projectId: "your-project-id",
  storageBucket: "your-project.appspot.com",
  messagingSenderId: "123456789",
  appId: "your-app-id"
}
```

3. **Deploy to Vercel**
```bash
# Install Vercel CLI
npm install -g vercel

# Build and deploy
npm run build
vercel --prod
```

4. **Set Environment Variables in Vercel**
- Go to Vercel Dashboard → Project → Settings → Environment Variables
- Add: `VITE_API_URL` = `https://your-backend-url.vercel.app`

### Step 3: Backend Deployment

1. **Prepare Backend**
```bash
cd backend-fastapi
pip install -r requirements.txt
```

2. **Create .env file**
```bash
GEMINI_API_KEY=AIzaSyA9BZlHdIZ6ihdpx-A2uxgAhVV8N7P1t8Y
FIREBASE_PROJECT_ID=your-project-id
```

3. **Deploy to Vercel**
```bash
vercel --prod
```

4. **Set Environment Variables in Vercel**
- `GEMINI_API_KEY` = `AIzaSyA9BZlHdIZ6ihdpx-A2uxgAhVV8N7P1t8Y`
- `FIREBASE_PROJECT_ID` = your Firebase project ID

### Step 4: Update Frontend API URL

1. **Get Backend URL** from Vercel deployment
2. **Update Frontend** environment variable:
   - Vercel Dashboard → Frontend Project → Settings → Environment Variables
   - Update `VITE_API_URL` with backend URL
3. **Redeploy Frontend**

### Step 5: Testing Deployment

1. **Test Authentication**
   - Register new user
   - Complete onboarding

2. **Test Chat Feature**
   - Send message to EMBER
   - Verify AI responses

3. **Test Memory Book**
   - Save conversation
   - View emotional trends

4. **Test Soothing Space**
   - Analyze sentiment
   - Get personalized content

## Alternative: Firebase Hosting

### Frontend on Firebase Hosting

```bash
cd frontend-vue
npm run build

cd ../firebase-config
firebase init hosting
# Select dist folder from frontend-vue
firebase deploy --only hosting
```

### Backend on Google Cloud Run

```bash
cd backend-fastapi

# Create Dockerfile
cat > Dockerfile << EOF
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
EOF

# Deploy to Cloud Run
gcloud run deploy ember-backend --source . --platform managed --region us-central1
```

## Environment Variables Reference

### Frontend (.env)
```
VITE_API_URL=https://your-backend-url.vercel.app
VITE_FIREBASE_API_KEY=your-firebase-api-key
VITE_FIREBASE_AUTH_DOMAIN=your-project.firebaseapp.com
VITE_FIREBASE_PROJECT_ID=your-project-id
```

### Backend (.env)
```
GEMINI_API_KEY=AIzaSyA9BZlHdIZ6ihdpx-A2uxgAhVV8N7P1t8Y
FIREBASE_PROJECT_ID=your-project-id
FIREBASE_PRIVATE_KEY_ID=your-private-key-id
FIREBASE_PRIVATE_KEY="-----BEGIN PRIVATE KEY-----\nyour-private-key\n-----END PRIVATE KEY-----\n"
FIREBASE_CLIENT_EMAIL=firebase-adminsdk-xxxxx@your-project.iam.gserviceaccount.com
```

## Troubleshooting

### Common Issues

1. **CORS Errors**
   - Ensure backend CORS is configured for frontend domain
   - Check Vercel function logs

2. **Firebase Auth Issues**
   - Verify Firebase config in frontend
   - Check Firebase console for auth settings

3. **Gemini API Errors**
   - Verify API key is correct
   - Check API quotas and billing

4. **Build Failures**
   - Check Node.js version compatibility
   - Verify all dependencies are installed

### Monitoring

1. **Vercel Analytics**
   - Enable in Vercel dashboard
   - Monitor performance and errors

2. **Firebase Console**
   - Monitor authentication
   - Check Firestore usage

3. **Error Tracking**
   - Add Sentry for error monitoring
   - Set up alerts for critical issues

## Performance Optimization

### Frontend
- Enable Vercel Edge Functions
- Use Vercel Image Optimization
- Implement lazy loading for components

### Backend
- Use Vercel Serverless Functions
- Implement response caching
- Optimize Gemini API calls

## Security Checklist

- [ ] Firebase security rules deployed
- [ ] Environment variables secured
- [ ] HTTPS enabled (automatic with Vercel)
- [ ] API rate limiting implemented
- [ ] Input validation on all endpoints
- [ ] CORS properly configured

## Cost Estimation (Free Tier)

### Vercel Free Tier
- 100GB bandwidth/month
- 100 serverless function invocations/day
- Custom domains included

### Firebase Free Tier
- 50,000 reads/day
- 20,000 writes/day
- 1GB storage

### Gemini API Free Tier
- 15 requests/minute
- 1,500 requests/day

**Total Monthly Cost: $0** (within free tier limits)

## Scaling Beyond Free Tier

### When to Upgrade
- >1000 daily active users
- >10,000 API calls/day
- Need for advanced analytics

### Upgrade Path
1. **Vercel Pro** ($20/month)
2. **Firebase Blaze** (pay-as-you-go)
3. **Gemini API Paid** (pay-per-request)

## Support

- **Documentation**: Check README.md
- **Issues**: GitHub Issues
- **Deployment Help**: Vercel Support
- **Firebase Help**: Firebase Support