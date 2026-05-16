# MITM Connect

## What This Is

MITM Connect is a proof-of-concept internal web application designed for isolated cybersecurity laboratory environments. It combines a realistic "Staff Authentication" portal with a real-time "Corporate Chatroom" to demonstrate the vulnerability of unencrypted HTTP traffic to non-technical users.

## Core Value

Demonstrate the absolute vulnerability of unencrypted HTTP traffic by providing a trustworthy-looking "Black Box" environment that can be easily sniffed and exploited in a controlled lab setting.

## Requirements

### Validated

(None yet — ship to validate)

### Active

- [ ] **Single-File Deployment**: All Python logic and front-end code must reside in `chat_app.py`.
- [ ] **Standard Port Access**: Binds to `0.0.0.0:80` for easy access via IP without port numbers.
- [ ] **Authentication Gate**: Functional (but open) login portal that tracks usernames in sessions.
- [ ] **Real-Time Chat**: WebSocket-based broadcast of messages to all connected clients.
- [ ] **Insecure by Design**: Explicitly omit `Secure` and `HttpOnly` flags from session cookies.
- [ ] **High-Visibility Logging**: Aggressive plaintext logging of all network events to stdout.
- [ ] **Professional Aesthetics**: Clean, modern "Corporate" UI to build user trust.

### Out of Scope

- **Credential Validation** — Accept any username/password to simulate an open, vulnerable portal.
- **Persistent Database** — Messages and sessions are transient (in-memory) for lab simplicity.
- **HTTPS/TLS** — Purposefully excluded to demonstrate unencrypted traffic risks.
- **Educational UI Hints** — UI remains a "Black Box" to maximize the impact of the reveal.

## Context

- **Environment**: Isolated cybersecurity laboratory.
- **Audience**: Non-technical users being shown network security risks.
- **Use Case**: Used alongside MITM tools (Wireshark, Kali sniffers) to show data interception.

## Constraints

- **Single-File**: `chat_app.py` must contain all logic and templates for portability.
- **Port 80**: Must run on port 80 (requires appropriate permissions).
- **Tech Stack**: Flask, Flask-SocketIO, Vanilla JS (Socket.io CDN).

## Key Decisions

| Decision | Rationale | Outcome |
|----------|-----------|---------|
| Omit HttpOnly/Secure | Enables demonstration of session hijacking and sniffing. | — Pending |
| Plaintext stdout logging | Reinforces the "plaintext" nature of the data on the server side. | — Pending |
| Professional UI | Increases user trust, making the "reveal" of the vulnerability more impactful. | — Pending |

## Evolution

This document evolves at phase transitions and milestone boundaries.

**After each phase transition** (via `/gsd-transition`):
1. Requirements invalidated? → Move to Out of Scope with reason
2. Requirements validated? → Move to Validated with phase reference
3. New requirements emerged? → Add to Active
4. Decisions to log? → Add to Key Decisions
5. "What This Is" still accurate? → Update if drifted

**After each milestone** (via `/gsd-complete-milestone`):
1. Full review of all sections
2. Core Value check — still the right priority?
3. Audit Out of Scope — reasons still valid?
4. Update Context with current state

---
*Last updated: 2026-05-16 after initialization*
