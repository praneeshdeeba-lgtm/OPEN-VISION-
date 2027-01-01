OPEN VISION – Troubleshooting

1. Website Does Not Open

Possible causes:

- Backend is not running.
- Incorrect port.
- Server startup error.

Check:

python auth_backend.py

Open "http://127.0.0.1:8000".

2. NOVA Does Not Respond

Possible causes:

- llama.cpp server is stopped.
- Model failed to load.
- Incorrect model API address.

Check:

http://127.0.0.1:8081

Confirm that the local model server is running.

3. Registration Fails

Check:

- Database initialization.
- Required registration fields.
- Backend error messages.
- Browser developer console.

4. Login Fails

Check:

- Username and password.
- Account approval status.
- Session configuration.
- Database availability.

5. Administrator Page Does Not Work

Check that the administrator account was created using "create_admin.py" and that you are using the correct administrator login.

6. Database Errors

Initialize the database if it has not been created:

python setup_auth.py

Do not delete an existing database without making a backup.

7. Public Tunnel Does Not Work

Check:

- Whether the backend is running.
- Whether the Cloudflare tunnel is active.
- Whether the allowed-origin configuration includes the intended HTTPS domain.
- Whether secure cookies are configured correctly.

A working tunnel does not automatically make authentication and chat work publicly.

8. Still Having Problems?

Open a GitHub issue with:

- A clear description.
- Steps to reproduce.
- Relevant error messages.
- Operating system and Python version.

Never include passwords, API keys, session cookies, or private database files in an issue.
