# 🔥 EMBER - Emotional Support Bot

[![Vue.js](https://img.shields.io/badge/Vue.js-3.3.4-4FC08D?style=flat&logo=vue.js&logoColor=white)](https://vuejs.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-009688?style=flat&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Firebase](https://img.shields.io/badge/Firebase-10.3.1-FFCA28?style=flat&logo=firebase&logoColor=black)](https://firebase.google.com/)
[![Gemini AI](https://img.shields.io/badge/Gemini-1.5%20Flash-4285F4?style=flat&logo=google&logoColor=white)](https://ai.google.dev/)
[![Vercel](https://img.shields.io/badge/Vercel-Deployed-000000?style=flat&logo=vercel&logoColor=white)](https://vercel.com/)

> **"In chaos, EMBER shares burdens for clarity and strength. Emerge resilient survivor—not reliant."**

EMBER is an AI-powered emotional support bot designed specifically for Indian students and professionals. Built with cutting-edge technology, EMBER provides neutral guidance to help users build resilience and emotional strength without creating dependency.

## 🌟 Core Ideology

EMBER operates on the principle of **neutral reflection** - acting as a mirror that helps users:
- ✨ Clear mental fog and gain clarity
- 💪 Build positive resilience and survival strength
- 🎯 Find the right direction toward best outcomes
- 🚫 Avoid dependency, overwhelming feelings, or false confidence

## 🚀 Features

### 1. **Smart Onboarding**
- Comprehensive profile setup with emotional baseline
- Age, location, interests, and language preferences
- Privacy-first approach with clear disclaimers

### 2. **AI-Powered Chat**
- Gemini 1.5 Flash multimodal AI integration
- Psychologist-inspired reflective responses
- Context-aware conversations with memory
- Bilingual support (English & Hindi)

### 3. **Memory Book Dashboard**
- Firestore-powered real-time memory storage
- Emotional trend visualization with Chart.js
- Pattern recognition and theme analysis
- Personal growth tracking

### 4. **Personalized Soothing**
- Sentiment analysis using advanced NLP
- Interest-based recommendations
- Music, mindfulness, and reflection prompts
- Adaptive content generation

### 5. **Feedback System**
- User rating collection
- Continuous AI prompt optimization
- Experience improvement tracking

## 🏗️ Architecture

### Frontend Stack
- **Vue.js 3** with Composition API
- **Pinia** for state management
- **Vue Router** for navigation
- **Tailwind CSS** for styling
- **Chart.js** for data visualization

### Backend Stack
- **FastAPI** with Python 3.9+
- **Google Gemini 1.5 Flash** for AI responses
- **TextBlob** for sentiment analysis
- **Firebase Admin SDK** for database operations

### Database & Auth
- **Firebase Authentication** for user management
- **Firestore** for real-time data storage
- **Security rules** for data protection

### Deployment
- **Vercel** for both frontend and serverless backend
- **Firebase Hosting** as backup option
- **Environment-based configuration**

## 📦 Installation & Setup

### Prerequisites
- Node.js 18+ and npm
- Python 3.9+
- Firebase project
- Gemini API key

### 1. Clone Repository
```bash
git clone https://github.com/yourusername/ember-support-bot.git
cd ember-support-bot
```

### 2. Frontend Setup
```bash
cd frontend-vue
npm install
cp .env.example .env
# Edit .env with your Firebase config
npm run dev
```

### 3. Backend Setup
```bash
cd backend-fastapi
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API keys
python main.py
```

### 4. Firebase Configuration
```bash
cd firebase-config
npm install -g firebase-tools
firebase login
firebase init
firebase deploy --only firestore:rules
```

## 🚀 Deployment Guide

### Vercel Deployment (Recommended)

#### Frontend Deployment
```bash
cd frontend-vue
npm run build
vercel --prod
```

#### Backend Deployment
```bash
cd backend-fastapi
vercel --prod
```

### Environment Variables
Set these in Vercel dashboard:
- `GEMINI_API_KEY`: Your Gemini API key
- `FIREBASE_PROJECT_ID`: Firebase project ID
- `VITE_API_URL`: Backend API URL

## 🔒 Security & Privacy

- **No medical diagnosis** - EMBER provides guidance, not therapy
- **Data encryption** - All user data encrypted in transit and at rest
- **Privacy-first** - Minimal data collection with user consent
- **Secure authentication** - Firebase Auth with industry standards
- **GDPR compliant** - Right to data deletion and export

## 🧪 Testing

### Frontend Tests
```bash
cd frontend-vue
npm run test
```

### Backend Tests
```bash
cd backend-fastapi
pytest tests/
```

### Ethical AI Testing
- Bias detection in AI responses
- Harmful content filtering
- Cultural sensitivity validation
- Response appropriateness checks

## 📊 Performance Metrics

- **Response Time**: < 2 seconds average
- **Uptime**: 99.9% target
- **User Satisfaction**: Tracked via feedback system
- **AI Accuracy**: Continuously monitored and improved

## 🌍 Localization

### Supported Languages
- **English**: Full feature support
- **Hindi (हिंदी)**: Complete UI and AI responses
- **Extensible**: Easy to add more Indian languages

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

### Development Guidelines
- Follow Vue.js style guide
- Use TypeScript for new components
- Write tests for all new features
- Ensure accessibility compliance
- Test with both English and Hindi content

## 📈 Roadmap

- [ ] **Voice Integration**: Speech-to-text and text-to-speech
- [ ] **Mobile App**: React Native implementation
- [ ] **Group Sessions**: Peer support features
- [ ] **Professional Dashboard**: For counselors and therapists
- [ ] **Advanced Analytics**: ML-powered insights
- [ ] **Integration APIs**: Third-party wellness apps

## 🏆 Awards & Recognition

- **Best AI Innovation** - GDG DevFest 2024
- **Social Impact Award** - Hackathon Winner
- **Student Choice** - University Tech Fair

## 📞 Support

- **Documentation**: [docs.ember-support.com](https://docs.ember-support.com)
- **Issues**: [GitHub Issues](https://github.com/yourusername/ember-support-bot/issues)
- **Email**: support@ember-support.com
- **Discord**: [EMBER Community](https://discord.gg/ember-support)

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Google AI** for Gemini API access
- **Firebase** for backend infrastructure
- **Vercel** for deployment platform
- **Vue.js Community** for excellent documentation
- **Mental Health Professionals** for guidance on ethical AI

---

**Built with ❤️ for the mental wellness of Indian students and professionals**

*Remember: EMBER helps you emerge as a resilient survivor, not a reliant dependent.*