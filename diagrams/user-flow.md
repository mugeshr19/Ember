```mermaid
flowchart TD
    A[User Visits EMBER] --> B{Authenticated?}
    B -->|No| C[Login/Register]
    B -->|Yes| D{Profile Complete?}
    C --> D
    D -->|No| E[Onboarding Form]
    D -->|Yes| F[Dashboard]
    E --> F
    
    F --> G[Choose Feature]
    G --> H[Chat with EMBER]
    G --> I[View Memory Book]
    G --> J[Soothing Space]
    
    H --> K[Send Message]
    K --> L[Gemini AI Processing]
    L --> M[EMBER Response]
    M --> N{Save to Memory?}
    N -->|Yes| O[Store in Firestore]
    N -->|No| H
    O --> H
    
    I --> P[View Emotional Trends]
    I --> Q[Browse Past Memories]
    P --> R[Chart.js Visualization]
    Q --> S[Memory Details]
    
    J --> T[Describe Current Feeling]
    T --> U[Sentiment Analysis]
    U --> V[Generate Soothing Content]
    V --> W[Display Personalized Recommendations]
    W --> X{Save Session?}
    X -->|Yes| O
    X -->|No| J
    
    style A fill:#14b8a6,stroke:#0f766e,color:#fff
    style F fill:#14b8a6,stroke:#0f766e,color:#fff
    style L fill:#4285f4,stroke:#1a73e8,color:#fff
    style O fill:#4285f4,stroke:#1a73e8,color:#fff
```