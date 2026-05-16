# MITM Connect

A high-fidelity, "Insecure by Design" real-time messenger built for cybersecurity laboratories to demonstrate Man-in-the-Middle (MITM) attacks, packet sniffing, and session hijacking.

## 🚀 About the Project
**MITM Connect** is a professional-grade chat application built using **Flask** and **Socket.IO**. While it features a premium, full-screen UI inspired by Telegram and WhatsApp, it is purposefully engineered with critical security vulnerabilities. 

By omitting standard industry protections (such as HTTPS, `HttpOnly` cookie flags, and `Secure` session markers), the application provides a perfect sandbox for students and security researchers to practice intercepting plaintext traffic and hijacking user sessions in a controlled, educational environment.

---

## 🛠️ Technical Stack
- **Backend**: Flask, Flask-SocketIO (eventlet driver)
- **Frontend**: Responsive HTML5, Vanilla CSS (Glassmorphism layout), and JavaScript
- **Transport**: Standard TCP (HTTP/WebSockets)

---

## 🔓 Intentionally Implemented Vulnerabilities
To facilitate realistic security lab demonstrations, this application features the following:
1. **Plaintext Transport**: The application runs exclusively over HTTP/WS, leaving all data (names, messages) readable in transit.
2. **Missing Cookie Flags**: The `session` cookie does not use `HttpOnly` or `Secure` flags, allowing access via browser JavaScript (`document.cookie`).
3. **Plaintext Console Logging**: The server console automatically intercepts and displays all login events and message broadcasts in plaintext.

---

## 💻 How to Run

### Prerequisites
Make sure you have Python installed, then install the dependencies:
```bash
pip install flask flask-socketio eventlet
```

### Starting the Server
Run the application using:
```bash
python chat_app.py
```

Once started, the console will display the local and network access links:
```text
============================================================
SECURECLOUD MESSENGER IS LIVE
Local Access:   http://localhost:5000
Network Access: http://192.168.0.243:5000 (Use for Device 2)
============================================================
```

---

## 🧪 Laboratory Experiments

### Lab 1: Plaintext Packet Sniffing (Wireshark)
1. Start the server and log in as "Alice" from a mobile device or a second PC.
2. Start **Wireshark** on the attacker machine and begin capturing traffic on your network interface.
3. Apply the filter: `http` or `tcp.port == 5000`.
4. Send a message on the chat. You will capture the WebSocket or HTTP payload containing the message body in clear plaintext.

### Lab 2: Session Hijacking (Cookie Theft)
1. Open the app on **Device A** and log in.
2. Open the browser's developer console (F12) on **Device A** and type:
   ```javascript
   document.cookie
   ```
3. Copy the value of the `session` cookie.
4. On **Device B** (Attacker), navigate to the login page. Open the developer console and inject the stolen cookie:
   ```javascript
   document.cookie = "session=STOLEN_VALUE_HERE";
   ```
5. Refresh the page on **Device B**. You will instantly be logged in as the user from Device A without providing any credentials.

---

## ⚠️ Educational Disclaimer
This project is built strictly for **educational purposes** and cybersecurity demonstrations in isolated laboratory environments. Do not deploy this application on public-facing servers or production networks.
