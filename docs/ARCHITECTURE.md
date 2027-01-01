OPEN VISION – System Architecture

1. Overview

OPEN VISION is an experimental local-AI platform featuring NOVA, an AI assistant powered by a locally hosted language model.

The system uses a Python backend to connect the web interface, authentication system, database, and local AI inference server.

2. Architecture

              USER
                |
                v
          WEB INTERFACE
          (HTML / CSS / JS)
                |
                v
          PYTHON BACKEND
          (auth_backend.py)
                |
        +-------+-------+
        |               |
        v               v
     SQLITE          LLAMA.CPP
    DATABASE         MODEL SERVER
        |               |
        v               v
  USER ACCOUNTS      LOCAL LLM
  AND SESSIONS           |
                        v
                      NOVA
                        |
                        v
                 AI RESPONSE
                        |
                        v
                   WEB USER

3. Main Components

Web Interface

The frontend provides the browser-based experience.

Current pages:

- "index.html" – Main NOVA interface.
- "account.html" – Account registration and login.
- "admin.html" – Administrator interface.

Python Backend

"auth_backend.py" handles:

- HTTP requests.
- User registration.
- User authentication.
- Session management.
- Administrator operations.
- NOVA chat requests.

Database

SQLite stores account and session information.

Database location:

data/open_vision_auth.db

The database is generated locally and must not be committed to GitHub.

Local AI Engine

OPEN VISION communicates with a local "llama.cpp" server.

Expected API endpoint:

http://127.0.0.1:8081/v1/chat/completions

NOVA uses the model server to generate responses.

4. Request Flow

1. A user opens the website.
2. The frontend communicates with the Python backend.
3. The backend checks authentication when required.
4. The backend sends authorized chat requests to the local model server.
5. The model generates a response.
6. The backend returns the response to the frontend.

5. Design Goals

- Local AI execution.
- Lightweight architecture.
- Open-source development.
- Accessible hardware requirements.
- Modular development.
- Future community collaboration.

6. Current Limitations

- Community-wide learning is not implemented.
- Distributed AI nodes are planned, not implemented.
- Conversation persistence is not currently documented as a supported feature.
- Public deployment requires additional security configuration.

---

OPEN VISION – Built for open experimentation.
