```mermaid
graph TB
    subgraph "Frontend Layer"
        A[Vue.js 3 SPA]
        B[Pinia Store]
        C[Vue Router]
    end
    
    subgraph "Backend Layer"
        D[FastAPI Server]
        E[Gemini AI Service]
        F[Sentiment Analysis]
        G[Soothing Service]
    end
    
    subgraph "Google Cloud Services"
        H[Firebase Auth]
        I[Firestore DB]
        J[Gemini 1.5 Flash API]
    end
    
    subgraph "Deployment"
        K[Vercel Frontend]
        L[Vercel Serverless Functions]
    end
    
    A --> B
    A --> C
    A --> D
    D --> E
    D --> F
    D --> G
    E --> J
    B --> H
    B --> I
    A --> K
    D --> L
    
    style A fill:#14b8a6,stroke:#0f766e,color:#fff
    style D fill:#14b8a6,stroke:#0f766e,color:#fff
    style J fill:#4285f4,stroke:#1a73e8,color:#fff
    style H fill:#4285f4,stroke:#1a73e8,color:#fff
    style I fill:#4285f4,stroke:#1a73e8,color:#fff
```