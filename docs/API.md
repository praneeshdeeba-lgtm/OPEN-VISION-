OPEN VISION – API Documentation

1. Overview

OPEN VISION uses a Python HTTP backend to provide communication between its web interface, authentication system, and NOVA AI assistant.

Base URL during local development:

http://127.0.0.1:8000

2. Public GET Endpoints

Endpoint| Description
"/api/status"| Returns application status
"/api/nodes"| Returns node information
"/api/knowledge"| Returns knowledge information
"/api/feedback"| Returns feedback information
"/api/auth/status"| Checks authentication status

The node, knowledge, and feedback endpoints currently return empty lists.

3. Protected GET Endpoints

Endpoint| Description
"/api/admin/pending"| Retrieves pending account approvals

Administrator authentication is required for administrative operations.

4. Authentication Endpoints

Method| Endpoint| Purpose
POST| "/api/register"| Registers a user
POST| "/api/login"| Authenticates a user
POST| "/api/admin/login"| Administrator login
POST| "/api/logout"| Ends the current session
POST| "/api/admin/decision"| Handles account approval decisions

5. NOVA Chat

Endpoint

POST /api/nova/chat

This endpoint sends an authenticated user's chat request to the local language model server.

Authentication is required.

The backend communicates with:

http://127.0.0.1:8081/v1/chat/completions

6. Request Security

The backend uses origin checks and session-based authentication.

Requests must follow the backend's accepted request format.

Do not expose private credentials, session tokens, or database information.

7. Error Handling

Requests may fail because of:

- Missing authentication.
- Invalid request data.
- Disallowed request origin.
- Database errors.
- Local model server unavailability.

The exact HTTP status codes and response formats should be checked against the current backend implementation.

8. Development Notes

This documentation describes the current intended API surface.

Before integrating another application, inspect "auth_backend.py" for the exact request fields, response formats, validation rules, and status codes.

---

OPEN VISION API – Experimental development interface.
