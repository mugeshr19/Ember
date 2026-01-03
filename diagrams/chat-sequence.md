```mermaid
sequenceDiagram
    participant U as User
    participant V as Vue Frontend
    participant F as FastAPI Backend
    participant G as Gemini API
    participant FB as Firestore
    
    U->>V: Type message
    V->>V: Update UI (show typing)
    V->>F: POST /chat {message, user_id, context}
    F->>F: Build conversation context
    F->>G: Generate response with system prompt
    G-->>F: AI response
    F-->>V: {message: "EMBER response"}
    V->>V: Display EMBER message
    V-->>U: Show response
    
    opt Save to Memory
        U->>V: Click "Save to Memory"
        V->>FB: Store conversation in memories collection
        FB-->>V: Confirmation
        V-->>U: "Saved to Memory Book"
    end
    
    Note over U,FB: EMBER maintains neutral, reflective tone
    Note over F,G: System prompt ensures consistent personality
```