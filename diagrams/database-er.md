```mermaid
erDiagram
    USER {
        string uid PK
        string email
        timestamp created_at
    }
    
    PROFILE {
        string user_id PK,FK
        int age
        string location
        array interests
        int emotional_baseline
        string language
        boolean agreed_to_terms
        timestamp created_at
    }
    
    MEMORY {
        string id PK
        string user_id FK
        string incident
        string theme
        string coping
        string sentiment
        timestamp timestamp
    }
    
    CHAT_MESSAGE {
        string id PK
        string user_id FK
        string sender
        string message
        timestamp timestamp
        string session_id
    }
    
    FEEDBACK {
        string id PK
        string user_id FK
        int rating
        string comment
        string feature
        timestamp timestamp
    }
    
    USER ||--|| PROFILE : has
    USER ||--o{ MEMORY : creates
    USER ||--o{ CHAT_MESSAGE : sends
    USER ||--o{ FEEDBACK : provides
```