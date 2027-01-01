OPEN VISION – Configuration Guide

1. Overview

This document explains the main configuration settings used by OPEN VISION.

2. Backend Configuration

The main backend file is:

"auth_backend.py"

Important settings include:

Setting| Current value
Backend host| "127.0.0.1"
Backend port| "8000"
Model API| "http://127.0.0.1:8081/v1/chat/completions"
Session lifetime| 7 days
Maximum request body| 8192 bytes

3. Allowed Origins

The current development configuration allows:

- "http://127.0.0.1:8000"
- "http://localhost:8000"

A public deployment requires carefully configuring allowed origins for the actual HTTPS domain.

4. AI Model Configuration

OPEN VISION connects to a local "llama.cpp" server.

Expected endpoint:

"http://127.0.0.1:8081/v1/chat/completions"

The selected GGUF model is managed separately by the model server.

5. Database Configuration

Database location:

"data/open_vision_auth.db"

SQLite stores user accounts and sessions.

Do not upload the database to GitHub.

6. Environment Variables

No ".env" configuration interface is currently documented as implemented. Check the backend source before introducing environment variables.

7. Security Recommendations

- Keep the model API private.
- Use HTTPS for public deployment.
- Protect administrator credentials.
- Never publish session tokens.
- Review origin and cookie settings before deployment.

---

Configuration details may change as OPEN VISION develops.
