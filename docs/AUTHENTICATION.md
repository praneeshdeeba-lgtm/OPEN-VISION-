OPEN VISION – Authentication

1. Overview

OPEN VISION includes an authentication system that controls access to protected features, including NOVA chat.

2. Registration

Users can register through the account page.

The backend processes registration requests and stores account information in SQLite.

3. Login

Registered users can log in through the website.

Successful authentication creates a session.

4. Account Approval

OPEN VISION supports administrator approval for user accounts.

The administrator can review pending registrations and make approval decisions.

5. Administrator Access

The administrator account is created using:

"create_admin.py"

Run:

python create_admin.py

The script requests a password interactively.

Never publish administrator credentials.

6. Sessions

The backend uses session-based authentication.

The configured session lifetime is seven days.

Session cookies use security-related attributes, including HttpOnly and SameSite settings.

HTTPS deployment should be configured carefully to ensure secure cookies are used.

7. Logout

Users can end their current session using the logout functionality.

8. Security

- Use strong passwords.
- Never share session cookies.
- Keep database files private.
- Protect administrator access.
- Use HTTPS for public deployments.

Authentication functionality is experimental and requires further security review before production deployment.
