OPEN VISION

An experimental open-source AI assistant platform powered by local AI.

OPEN VISION is a community-oriented project built to make AI experimentation and access more open. It includes NOVA, a locally hosted AI assistant designed to run using a local language model.

Current Features

- NOVA AI: Chat with a locally hosted language model.
- User registration: Users can create accounts.
- Login system: Registered users can log in.
- Admin approval: Administrators can review and approve accounts.
- Protected chat: NOVA chat requires an authenticated account.
- Local model connection: The web backend communicates with a local "llama.cpp" server.
- Web interface: A browser-based interface for interacting with NOVA.

Project Structure

OPEN-VISION/
│
├── auth_backend.py
├── setup_auth.py
├── create_admin.py
│
├── static/
│   ├── index.html
│   ├── account.html
│   └── admin.html
│
├── docs/
├── screenshots/
│
├── .gitignore
├── README.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
└── SECURITY.md

The database and AI model files are intentionally excluded from the public repository.

🌐 Live Demo

Try OPEN VISION here:

https://rolls-brook-ventures-collar.trycloudflare.com

Requirements

- Python 3
- "llama.cpp"
- A compatible GGUF language model
- A device capable of running the selected model
- A modern web browser

Local Setup

1. Clone the repository

git clone https://github.com/praneeshdeeba-lgtm/OPEN-VISION-?tab=readme-ov-file
cd OPEN-VISION


2. Start the local AI model server

Start your compatible GGUF model using "llama-server".

The backend expects the model API at:

http://127.0.0.1:8081/v1/chat/completions

3. Initialize the database

python setup_auth.py

4. Create the administrator account

python create_admin.py

Choose a strong administrator password. Do not share it or commit it to GitHub.

5. Start OPEN VISION

python auth_backend.py

6. Open the website

Visit:

http://127.0.0.1:8000

Security Notes

- Never upload database files, passwords, API keys, private keys, or personal information.
- Keep the local model server private.
- Do not expose the development server directly to the public internet.
- Public deployment requires HTTPS, appropriate origin configuration, and additional security testing.
- The current project is experimental and is not yet production-hardened.

For security concerns, see "SECURITY.md" (SECURITY.md).

Community Contributions

OPEN VISION welcomes contributions from developers and AI enthusiasts.

You can contribute by:

- Improving NOVA.
- Improving the web interface.
- Finding and reporting bugs.
- Improving security.
- Writing documentation.
- Developing future community features.

Read "CONTRIBUTING.md" (CONTRIBUTING.md) before submitting contributions.

Please also follow our "CODE_OF_CONDUCT.md" (CODE_OF_CONDUCT.md).

Roadmap

Planned improvements include:

- Better NOVA responses.
- Improved conversation management.
- Community-contributed knowledge.
- Multiple connected AI nodes.
- Improved administration tools.
- More efficient model support.
- Better documentation and installation tools.

These are planned features, not claims about current functionality.

License

No open-source license has been selected yet. Until a license is added, standard copyright restrictions apply.

Project Vision

OPEN VISION is an experiment in making AI more accessible, collaborative, and open.

The goal is to build a platform where developers and users can explore local AI, improve the software, and contribute ideas toward its future.

Built with curiosity. Improved by the community.
