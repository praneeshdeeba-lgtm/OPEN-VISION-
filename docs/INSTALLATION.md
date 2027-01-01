OPEN VISION – Installation Guide

1. Introduction

This guide explains how to set up OPEN VISION locally.

OPEN VISION consists of:

- Python backend.
- Browser-based frontend.
- SQLite database.
- Local "llama.cpp" model server.
- NOVA AI assistant.

2. Requirements

Before installation, prepare:

- Python 3.
- "llama.cpp".
- A compatible GGUF language model.
- A modern web browser.
- A device with sufficient memory for your selected model.

3. Download the Project

Clone the repository:

git clone YOUR_GITHUB_REPOSITORY_URL
cd OPEN-VISION

Replace the URL with the actual GitHub repository address.

4. Start the AI Model Server

Install and configure "llama.cpp" separately.

Start its server with your selected GGUF model.

The OPEN VISION backend expects:

http://127.0.0.1:8081/v1/chat/completions

Make sure the model server is running before testing NOVA chat.

Keep the model API private and accessible only to the local backend.

5. Initialize the Database

Run:

python setup_auth.py

This initializes the SQLite authentication database.

6. Create an Administrator

Run:

python create_admin.py

Follow the prompts to create the administrator account.

Use a strong password and never publish it.

7. Start OPEN VISION

Run:

python auth_backend.py

8. Open the Website

Visit:

http://127.0.0.1:8000

You should see the OPEN VISION interface.

9. First-Time Usage

1. Open the website.
2. Register a user account.
3. Sign in using your account.
4. Wait for administrator approval if required.
5. Open NOVA chat after approval.
6. Send a test message.

10. Troubleshooting

Website does not open

Check whether the Python backend is running.

NOVA does not respond

Check whether the "llama.cpp" server is running at port 8081.

Database error

Run the database setup script and check that the "data/" directory is writable.

Login does not work

Check the account status and verify that the backend is running.

11. Security

Do not expose the development server directly to the internet.

Public deployment requires HTTPS, correct allowed-origin configuration, secure session handling, and additional security testing.

---

Installation status: OPEN VISION is experimental software under active development.
