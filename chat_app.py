from flask import Flask, session, redirect, url_for, request, render_template_string
from flask_socketio import SocketIO
from functools import wraps

# SecureCloud Messenger - Managed by MITS (Management & Information Technology Systems)
# Purposefully insecure configuration for cybersecurity demonstrations.

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secure_cloud_secret_2026'

# INSECURE BY DESIGN: Enable JS access to cookies
app.config['SESSION_COOKIE_HTTPONLY'] = False
app.config['SESSION_COOKIE_SECURE'] = False

socketio = SocketIO(app, cors_allowed_origins="*")

# --- LOGGING UTILITY ---

def log_event(event_type, user, details=""):
    """Aggressive plaintext logging for MITM demonstration impact."""
    border = "=" * 60
    print(f"\n{border}")
    print(f"[TRAFFIC ALERT] - {event_type.upper()}")
    print(f"USER: {user}")
    if details:
        print(f"DATA: {details}")
    print(f"TIMESTAMP: 2026-05-16")
    print(f"{border}\n")

# --- UI TEMPLATES ---

BASE_CSS = '''
@import url('https://fonts.googleapis.com/css2?family=Jost:wght@300;400;500;600;700&display=swap');

:root {
    --color-primary: #2563EB;
    --color-secondary: #3B82F6;
    --color-cta: #F97316;
    --color-background: #F8FAFC;
    --color-border: #E2E8F0;
    --color-text: #1E293B;
    --color-muted: #64748B;
    --shadow-sm: 0 1px 2px rgba(0,0,0,0.05);
}

* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: 'Jost', sans-serif; background-color: var(--color-background); color: var(--color-text); line-height: 1.5; height: 100vh; height: 100dvh; overflow: hidden; }

.btn { padding: 10px 20px; border-radius: 8px; font-weight: 500; cursor: pointer; transition: all 200ms ease; border: none; font-family: inherit; }
.btn-primary { background: var(--color-primary); color: white; }
.btn-primary:hover { background: #1D4ED8; }

.input { width: 100%; padding: 12px 18px; border: 1px solid var(--color-border); border-radius: 12px; font-size: 15px; margin-bottom: 1rem; transition: all 200ms; background: white; }
.input:focus { border-color: var(--color-primary); outline: none; box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.1); }

/* Messenger Layout */
.app-container { display: flex; flex-direction: column; height: 100vh; height: calc(var(--vh, 1vh) * 100); width: 100%; max-width: 800px; margin: 0 auto; background: white; box-shadow: 0 0 40px rgba(0,0,0,0.03); }
.chat-window { flex: 1; display: flex; flex-direction: column; position: relative; min-width: 0; }

.avatar { width: 40px; height: 40px; border-radius: 50%; background: #F1F5F9; display: flex; align-items: center; justify-content: center; font-weight: 600; color: #64748B; flex-shrink: 0; }

/* Chat Window Components */
.chat-header { padding: 16px 24px; border-bottom: 1px solid var(--color-border); display: flex; justify-content: space-between; align-items: center; background: rgba(255,255,255,0.8); backdrop-filter: blur(10px); z-index: 10; }
.chat-messages { flex: 1; padding: 24px; overflow-y: auto; background: #F8FAFC; display: flex; flex-direction: column; gap: 12px; }
.chat-input-area { padding: 20px 24px; border-top: 1px solid var(--color-border); background: white; padding-bottom: max(20px, env(safe-area-inset-bottom)); }

/* Bubbles */
.bubble-container { display: flex; flex-direction: column; max-width: 80%; }
.bubble-container.own { align-self: flex-end; align-items: flex-end; }
.bubble-container.other { align-self: flex-start; align-items: flex-start; }

.bubble { padding: 12px 18px; border-radius: 20px; font-size: 14px; position: relative; line-height: 1.5; box-shadow: var(--shadow-sm); }
.bubble-container.other .bubble { background: white; color: var(--color-text); border: 1px solid var(--color-border); border-bottom-left-radius: 4px; }
.bubble-container.own .bubble { background: var(--color-primary); color: white; border-bottom-right-radius: 4px; }
.bubble-time { font-size: 10px; color: var(--color-muted); margin-top: 5px; padding: 0 6px; }

/* Login Style */
.login-page { display: flex; justify-content: center; align-items: center; min-height: 100vh; background: #F1F5F9; }
.login-card { background: white; border-radius: 24px; padding: 56px 48px; width: 100%; max-width: 440px; text-align: center; box-shadow: 0 20px 25px -5px rgba(0,0,0,0.1); }
.login-logo { font-size: 28px; font-weight: 800; margin-bottom: 12px; letter-spacing: -1px; color: var(--color-primary); }
.login-logo span { color: var(--color-cta); }
.login-title { font-size: 24px; font-weight: 500; margin-bottom: 8px; color: #0F172A; }
.login-subtitle { font-size: 15px; color: #64748B; margin-bottom: 40px; }
'''

LOGIN_HTML = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sign in | MITM Connect</title>
    <style>
        ''' + BASE_CSS + '''
    </style>
</head>
<body>
    <div class="login-page">
        <div class="login-card">
            <div class="login-logo">MITM<span>Connect</span></div>
            <h1 class="login-title">Welcome</h1>
            <p class="login-subtitle">A simple, insecure chat for everyone.</p>
            
            <form method="POST" action="/login">
                <input type="text" name="name" class="input" placeholder="Your Name" required autofocus>
                <button type="submit" class="btn btn-primary" style="width: 100%; padding: 14px; font-size: 16px;">Enter Chat</button>
            </form>
        </div>
    </div>
</body>
</html>
'''

DASHBOARD_HTML = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>Chat | MITM Connect</title>
    <script src="https://cdn.socket.io/4.7.2/socket.io.min.js"></script>
    <style>
        ''' + BASE_CSS + '''
    </style>
</head>
<body>
    <div class="app-container">
        <!-- FULL SCREEN CHAT WINDOW -->
        <div class="chat-window">
            <div class="chat-header">
                <div style="display: flex; align-items: center; gap: 12px;">
                    <div class="avatar">{{ name[0].upper() }}</div>
                    <div>
                        <div style="font-weight: 600; font-size: 16px;">Chat</div>
                        <div style="font-size: 11px; color: #10B981; display: flex; align-items: center; gap: 4px;">
                            <span style="width: 6px; height: 6px; background: #10B981; border-radius: 50%;"></span>
                            Online
                        </div>
                    </div>
                </div>
                <div style="display: flex; gap: 16px;">
                    <a href="/logout" style="color: var(--color-muted); text-decoration: none;">
                        <svg width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1"></path></svg>
                    </a>
                </div>
            </div>
            
            <div class="chat-messages" id="message-list">
                <div style="text-align: center; margin: 10px 0;">
                    <span style="color: var(--color-muted); font-size: 11px; font-weight: 500;">Connection Interceptable • MITS-GATEWAY</span>
                </div>
            </div>

            <div class="chat-input-area">
                <div style="display: flex; gap: 12px; align-items: center;">
                    <input type="text" id="msg-input" class="input" style="margin-bottom: 0;" placeholder="Type a message...">
                    <button id="send-btn" class="btn" style="background: var(--color-primary); color: white; width: 48px; height: 48px; padding: 0; display: flex; align-items: center; justify-content: center; border-radius: 12px;">
                        <svg width="20" height="20" fill="currentColor" viewBox="0 0 24 24"><path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z"></path></svg>
                    </button>
                </div>
            </div>
        </div>
    </div>

    <script>
        // Fix for 100vh on mobile
        let vh = window.innerHeight * 0.01;
        document.documentElement.style.setProperty('--vh', `${vh}px`);
        window.addEventListener('resize', () => {
            let vh = window.innerHeight * 0.01;
            document.documentElement.style.setProperty('--vh', `${vh}px`);
        });

        const socket = io();
        const msgInput = document.getElementById('msg-input');
        const sendBtn = document.getElementById('send-btn');
        const msgList = document.getElementById('message-list');
        const currentName = "{{ name }}";

        function appendMessage(user, body) {
            const container = document.createElement('div');
            const isOwn = user === currentName;
            container.className = `bubble-container ${isOwn ? 'own' : 'other'}`;
            
            const now = new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'});
            
            container.innerHTML = `
                ${!isOwn ? `<div style="font-size: 11px; font-weight: 600; color: var(--color-muted); margin-bottom: 2px; margin-left: 8px;">${user}</div>` : ''}
                <div class="bubble">${body}</div>
                <div class="bubble-time">${now}</div>
            `;
            msgList.appendChild(container);
            msgList.scrollTop = msgList.scrollHeight;
        }

        function sendMessage() {
            const body = msgInput.value.trim();
            if (body) {
                socket.emit('message', body);
                msgInput.value = '';
            }
        }

        sendBtn.addEventListener('click', sendMessage);
        msgInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') sendMessage();
        });

        socket.on('message', (data) => {
            appendMessage(data.user, data.body);
        });

        socket.on('connect', () => {
            console.log('Connected to SecureCloud Gateway');
        });
    </script>
</body>
</html>
'''

# --- ROUTES ---

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'name' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
@login_required
def index():
    return render_template_string(DASHBOARD_HTML, name=session['name'])

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        name = request.form.get('name', 'Anonymous')
        session['name'] = name
        log_event("authentication attempt", name, "Joined the chat")
        return redirect(url_for('index'))
    return render_template_string(LOGIN_HTML)

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# --- SOCKET EVENTS ---

@socketio.on('message')
def handle_message(msg_body):
    user = session.get('name', 'Anonymous')
    log_event("message broadcast", user, msg_body)
    socketio.emit('message', {'user': user, 'body': msg_body})

if __name__ == '__main__':
    import socket
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)
    
    print("\n" + "="*60)
    print("SECURECLOUD MESSENGER IS LIVE")
    print(f"Local Access:   http://localhost:5000")
    print(f"Network Access: http://{local_ip}:5000 (Use this for Device 2)")
    print("="*60 + "\n")
    
    socketio.run(app, host='0.0.0.0', port=5000, debug=True)
