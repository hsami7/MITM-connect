# Roadmap: MITM Connect

**Core Value:** Demonstrate the absolute vulnerability of unencrypted HTTP traffic by providing a trustworthy-looking "Black Box" environment that can be easily sniffed and exploited in a controlled lab setting.

## Phase 1: Core Foundation & Insecure Configuration

Establish the base Flask application with purposefully insecure session handling and port 80 binding.

- [ ] **Establish Base App**: Set up Flask with Flask-SocketIO and insecure cookie configuration.
- [ ] **Port 80 Binding**: Configure binding to `0.0.0.0:80`.
- [ ] **Insecure Cookies**: Omit `HttpOnly` and `Secure` flags.

## Phase 2: Authentication & Professional UI

Implement the "Staff Authentication" portal and the "Corporate Chatroom" dashboard with a professional, believable aesthetic.

- [ ] **Login Portal**: Create the "Staff Authentication" view and `/login` route.
- [ ] **Session Tracking**: Store usernames in the session after login.
- [ ] **Dashboard UI**: Build the "Corporate Chatroom" dashboard layout.

## Phase 3: Real-Time Chat & Terminal Logging

Integrate real-time messaging via WebSockets and implement aggressive plaintext stdout logging.

- [ ] **WebSocket Integration**: Implement broadcasting of messages to all clients.
- [ ] **Plaintext Logging**: Add high-visibility stdout alerts for logins and messages.
- [ ] **Final Polish**: Ensure single-file portability and "Black Box" authenticity.

---
*Last updated: 2026-05-16 after initialization*
