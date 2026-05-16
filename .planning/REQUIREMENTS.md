# Requirements: MITM Connect

**Defined:** 2026-05-16
**Core Value:** Demonstrate the absolute vulnerability of unencrypted HTTP traffic by providing a trustworthy-looking "Black Box" environment that can be easily sniffed and exploited in a controlled lab setting.

## v1 Requirements

Requirements for initial release. Each maps to roadmap phases.

### Authentication

- [ ] **AUTH-01**: User can log in by entering any username and password
- [ ] **AUTH-02**: User session is tracked via a cookie (insecure by design)
- [ ] **AUTH-03**: User can log out to clear the session

### Real-Time Chat

- [ ] **CHAT-01**: Authenticated users can send messages to a shared room
- [ ] **CHAT-02**: Messages are broadcast to all connected clients in real-time
- [ ] **CHAT-03**: Chat history is visible for the duration of the session

### Insecurity & Logging

- [ ] **INSEC-01**: Session cookies must NOT have `HttpOnly` or `Secure` flags
- [ ] **INSEC-02**: Application must serve over plaintext HTTP on port 80
- [ ] **LOG-01**: All login and message events must be printed in plaintext to stdout

### User Interface

- [ ] **UI-01**: Professional "Staff Authentication" login portal
- [ ] **UI-02**: Clean "Corporate Chatroom" dashboard layout
- [ ] **UI-03**: No educational hints or warnings (pure "Black Box")

## Out of Scope

| Feature | Reason |
|---------|--------|
| Credential Validation | Purposefully omitted to simplify lab setup and focus on sniffing. |
| Persistent Storage | Messages and sessions are transient for laboratory use. |
| HTTPS/TLS | Explicitly excluded to demonstrate unencrypted traffic risks. |

## Traceability

Which phases cover which requirements. Updated during roadmap creation.

| Requirement | Phase | Status |
|-------------|-------|--------|
| AUTH-01 | Phase 1 | Pending |
| AUTH-02 | Phase 1 | Pending |
| AUTH-03 | Phase 1 | Pending |
| CHAT-01 | Phase 1 | Pending |
| CHAT-02 | Phase 1 | Pending |
| CHAT-03 | Phase 1 | Pending |
| INSEC-01 | Phase 1 | Pending |
| INSEC-02 | Phase 1 | Pending |
| LOG-01 | Phase 1 | Pending |
| UI-01 | Phase 1 | Pending |
| UI-02 | Phase 1 | Pending |
| UI-03 | Phase 1 | Pending |

**Coverage:**
- v1 requirements: 12 total
- Mapped to phases: 12
- Unmapped: 0 ✓

---
*Requirements defined: 2026-05-16*
*Last updated: 2026-05-16 after initial definition*
