# Diagram the Architecture of a Real Web Application

**Name:** Sanchit Kumar  
**Web Application:** GitHub  
**User Action:** User Login

---

## Objective

To understand how a user login request travels through a web application, from the browser to the server, database, and back to the client.

---

## Architecture Diagram

```text
                        CLIENT SIDE
+----------------------------------------------+
|                  Browser                     |
|----------------------------------------------|
| User enters username & password              |
| Clicks "Sign In"                             |
+----------------------+-----------------------+
                       |
                       | HTTPS POST /login
                       v
==================================================
                 INTERNET (HTTPS)
==================================================
                       |
                       v
                     SERVER SIDE
+----------------------------------------------+
|      Authentication Server                   |
|----------------------------------------------|
| Validates username & password                |
| Processes login request                      |
+----------------------+-----------------------+
                       |
                       v
+----------------------------------------------+
|              User Database                   |
|----------------------------------------------|
| Username                                     |
| Password Hash                                |
| User Information                             |
+----------------------+-----------------------+
                       |
                       v
+----------------------------------------------+
|      Session Management                      |
|----------------------------------------------|
| Creates session                              |
| Generates session cookie                     |
+----------------------+-----------------------+
                       |
                       | HTTP 200 OK + Cookie
                       v
+----------------------------------------------+
|                 Browser                      |
|----------------------------------------------|
| Stores session cookie                        |
| Loads GitHub Dashboard                       |
+----------------------------------------------+
```

---

## Client-Side Responsibilities

- Displays the login page.
- Accepts the username and password.
- Sends an HTTPS POST request to the server.
- Stores the session cookie.
- Displays the dashboard after successful login.

---

## Server-Side Responsibilities

- Receives the login request.
- Validates user credentials.
- Queries the user database.
- Creates a login session.
- Returns an HTTP response.

---

## State Management

The login state is maintained using a **session cookie**.

1. The server creates a session after successful authentication.
2. A session cookie is sent to the browser.
3. The browser stores the cookie.
4. Future requests automatically include the cookie so the server recognizes the logged-in user.

---

## Challenges

### Security

- HTTPS encrypts communication.
- Passwords are stored as hashes.
- Session cookies help protect user authentication.

### Scalability

- Load balancers distribute incoming traffic.
- Database replication and caching improve performance for millions of users.

---

## Conclusion

When a user logs into GitHub, the browser sends an HTTPS request to the authentication server. The server verifies the user's credentials using the database, creates a session, and returns a session cookie. The browser stores the cookie and uses it for future requests, allowing the user to remain logged in securely.

---