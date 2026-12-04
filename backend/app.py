import os
import re
import sys
import sqlite3
import hashlib
import secrets
import json
import time
import urllib.request
from datetime import datetime

# Ensure standard user site-packages are discovered if needed
candidate_paths = [
    r'C:\Users\ashis\AppData\Local\Programs\Python\Python313\Lib\site-packages',
    r'C:\Users\ashis\AppData\Roaming\Python\Python313\site-packages',
    r'C:\Users\ashis\AppData\Roaming\Python\Python312\site-packages',
]
for p in candidate_paths:
    if os.path.exists(p) and p not in sys.path:
        sys.path.append(p)

from flask import Flask, request, jsonify, send_file, send_from_directory

app = Flask(__name__, static_folder="../frontend/public")

# CORS middleware & cache control
@app.after_request
def add_cors_headers(response):
    response.headers['Access-Control-Allow-Origin'] = '*'
    response.headers['Access-Control-Allow-Methods'] = 'GET, POST, PUT, DELETE, OPTIONS'
    response.headers['Access-Control-Allow-Headers'] = 'Content-Type, Authorization'
    response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate, max-age=0'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '0'
    return response

# Handle OPTIONS preflight requests without shadowing GET routes
@app.before_request
def handle_options():
    if request.method == 'OPTIONS':
        return ('', 204)

if os.environ.get("VERCEL"):
    DB_PATH = "/tmp/railora.db"
else:
    DB_PATH = os.path.join(os.path.dirname(__file__), "railora.db")

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cursor = conn.cursor()

    # Users table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE,
        phone TEXT UNIQUE,
        password_hash TEXT NOT NULL DEFAULT '',
        salt TEXT NOT NULL DEFAULT '',
        provider TEXT NOT NULL DEFAULT 'email',
        avatar_url TEXT DEFAULT '',
        token TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Safe migrations for pre-existing local SQLite databases
    cursor.execute("PRAGMA table_info(users)")
    existing_cols = {row[1] for row in cursor.fetchall()}
    if 'phone' not in existing_cols:
        cursor.execute("ALTER TABLE users ADD COLUMN phone TEXT")
    if 'provider' not in existing_cols:
        cursor.execute("ALTER TABLE users ADD COLUMN provider TEXT NOT NULL DEFAULT 'email'")
    if 'avatar_url' not in existing_cols:
        cursor.execute("ALTER TABLE users ADD COLUMN avatar_url TEXT DEFAULT ''")

    # OTP verification table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS otp_codes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        phone TEXT NOT NULL,
        code_hash TEXT NOT NULL,
        expires_at REAL NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Saved Journeys table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS saved_journeys (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_email TEXT NOT NULL,
        train_no TEXT NOT NULL,
        train_name TEXT NOT NULL,
        origin TEXT NOT NULL,
        dest TEXT NOT NULL,
        fare REAL NOT NULL,
        travel_date TEXT,
        notes TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Trains master table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS trains (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        train_no TEXT UNIQUE NOT NULL,
        train_name TEXT NOT NULL,
        origin TEXT NOT NULL,
        dest TEXT NOT NULL,
        dep_time TEXT NOT NULL,
        arr_time TEXT NOT NULL,
        duration TEXT NOT NULL,
        min_fare REAL NOT NULL,
        platform_info TEXT,
        train_type TEXT,
        stops TEXT
    )
    """)

    # Populate default trains if table is empty
    cursor.execute("SELECT COUNT(*) as cnt FROM trains")
    if cursor.fetchone()['cnt'] == 0:
        seed_trains = [
            ('20607', 'Vande Bharat Express', 'MAS', 'SBC', '05:50 AM', '10:15 AM', '4h 25m', 950, 'MAS PF 2A / SBC PF 1', 'Vande Bharat SF', '["MAS", "KPD", "SBC"]'),
            ('12007', 'Shatabdi Express', 'MAS', 'SBC', '06:00 AM', '10:55 AM', '4h 55m', 740, 'MAS PF 2 / SBC PF 7', 'Shatabdi Superfast', '["MAS", "KPD", "SBC"]'),
            ('12609', 'Intercity Superfast Express', 'MAS', 'SBC', '13:35 PM', '19:55 PM', '6h 20m', 145, 'MAS PF 8 / SBC PF 4', 'Superfast Express', '["MAS", "AJJ", "KPD", "JTJ", "BWT", "KJM", "SBC"]'),
            ('12675', 'Kovai Superfast Express', 'MAS', 'CBE', '06:10 AM', '14:05 PM', '7h 55m', 180, 'MAS PF 10 / CBE PF 1', 'Intercity SF', '["MAS", "AJJ", "KPD", "SA", "ED", "TUP", "CBE"]'),
            ('12637', 'Pandian Superfast Express', 'MS', 'MDU', '21:40 PM', '05:35 AM', '7h 55m', 305, 'MS PF 4 / MDU PF 1', 'Overnight Express', '["MS", "TBM", "CGL", "VM", "VRI", "TPJ", "DG", "MDU"]'),
            ('12621', 'Tamil Nadu Superfast Express', 'MAS', 'NDLS', '22:00 PM', '06:30 AM', '32h 30m', 785, 'MAS PF 5 / NDLS PF 3', 'Superfast Express', '["MAS", "BZA", "WL", "BPQ", "NGP", "ET", "BPL", "GWL", "AGC", "NDLS"]')
        ]
        cursor.executemany("""
        INSERT INTO trains (train_no, train_name, origin, dest, dep_time, arr_time, duration, min_fare, platform_info, train_type, stops)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, seed_trains)

    conn.commit()
    conn.close()

# Password hashing helpers (PBKDF2-HMAC-SHA256)
def hash_password(password, salt=None):
    if not salt:
        salt = secrets.token_hex(16)
    hashed = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt.encode('utf-8'), 100000).hex()
    return hashed, salt

def verify_password(stored_hash, stored_salt, password):
    test_hash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), stored_salt.encode('utf-8'), 100000).hex()
    return secrets.compare_digest(stored_hash, test_hash)

# --- ROUTES ---

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({
        "status": "healthy",
        "app": "RAILORA Backend API",
        "version": "1.0.0",
        "timestamp": datetime.utcnow().isoformat()
    })

def _resolve_frontend_html():
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    for rel_path in ("index.html", "railora.html", os.path.join("public", "index.html"), os.path.join("frontend", "index.html")):
        candidate = os.path.join(root_dir, rel_path)
        if os.path.exists(candidate):
            return candidate
    return None

# Serve root website & HTML entrypoints
@app.route('/', methods=['GET'])
@app.route('/index.html', methods=['GET'])
@app.route('/railora.html', methods=['GET'])
def index():
    html_file = _resolve_frontend_html()
    if html_file:
        return send_file(html_file)
    return "RAILORA Backend Running. Website available at /railora.html", 404

# Auth Endpoints
def _normalize_phone(raw_phone):
    cleaned = re.sub(r'[^\d+]', '', (raw_phone or '').strip())
    if cleaned and not cleaned.startswith('+'):
        if len(cleaned) == 10:
            cleaned = '+91' + cleaned
        else:
            cleaned = '+' + cleaned
    return cleaned

def _serialize_user(row):
    return {
        "name": row["name"],
        "email": row["email"] or "",
        "phone": row["phone"] or "",
        "provider": row["provider"] or "email",
        "avatar": row["avatar_url"] or ""
    }

@app.route('/api/auth/config', methods=['GET'])
def auth_config():
    cid = (os.environ.get("GOOGLE_CLIENT_ID") or "").strip()
    if cid.startswith("your_google_oauth_client_id"):
        cid = ""
    return jsonify({
        "googleClientId": cid,
        "methods": ["google", "email", "phone"]
    })

@app.route('/api/auth/register', methods=['POST'])
def register():
    data = request.get_json() or {}
    name = (data.get('name') or '').strip()
    email = (data.get('email') or '').strip().lower()
    phone = _normalize_phone(data.get('phone') or '')
    password = data.get('password') or ''

    if not name or not email or not password:
        return jsonify({"error": "Full name, email address, and password are required."}), 400
    if not re.match(r'^[^\s@]+@[^\s@]+\.[^\s@]+$', email):
        return jsonify({"error": "Please enter a valid email address."}), 400
    if len(password) < 6:
        return jsonify({"error": "Password must be at least 6 characters long."}), 400

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM users WHERE email = ?", (email,))
    if cursor.fetchone():
        conn.close()
        return jsonify({"error": "An account with this email already exists. Please sign in instead."}), 409

    if phone:
        cursor.execute("SELECT id FROM users WHERE phone = ?", (phone,))
        if cursor.fetchone():
            conn.close()
            return jsonify({"error": "An account with this phone number already exists."}), 409

    pwd_hash, salt = hash_password(password)
    token = secrets.token_urlsafe(32)

    cursor.execute("""
    INSERT INTO users (name, email, phone, password_hash, salt, provider, token)
    VALUES (?, ?, ?, ?, ?, 'email', ?)
    """, (name, email, phone or None, pwd_hash, salt, token))
    conn.commit()
    conn.close()

    return jsonify({
        "message": "Account created successfully",
        "token": token,
        "user": {"name": name, "email": email, "phone": phone, "provider": "email", "avatar": ""}
    }), 201

@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.get_json() or {}
    identifier = (data.get('email') or data.get('identifier') or '').strip()
    password = data.get('password') or ''

    if not identifier or not password:
        return jsonify({"error": "Email/phone and password are required."}), 400

    conn = get_db()
    cursor = conn.cursor()
    if '@' in identifier:
        cursor.execute("SELECT * FROM users WHERE email = ?", (identifier.lower(),))
    else:
        cursor.execute("SELECT * FROM users WHERE phone = ?", (_normalize_phone(identifier),))
    user = cursor.fetchone()

    if not user or not user['password_hash'] or not verify_password(user['password_hash'], user['salt'], password):
        conn.close()
        return jsonify({"error": "Invalid email or password. Please check your credentials."}), 401

    token = secrets.token_urlsafe(32)
    cursor.execute("UPDATE users SET token = ? WHERE id = ?", (token, user['id']))
    conn.commit()
    user_payload = _serialize_user(user)
    conn.close()

    return jsonify({
        "message": "Signed in successfully",
        "token": token,
        "user": user_payload
    })

@app.route('/api/auth/google', methods=['POST'])
def google_auth():
    data = request.get_json() or {}
    credential = (data.get('credential') or '').strip()
    name = (data.get('name') or '').strip()
    email = (data.get('email') or '').strip().lower()
    avatar = (data.get('avatar') or '').strip()

    # If a real Google Identity Services ID token is supplied, verify it with Google
    if credential:
        try:
            url = f"https://oauth2.googleapis.com/tokeninfo?id_token={credential}"
            with urllib.request.urlopen(url, timeout=8) as resp:
                token_info = json.loads(resp.read().decode('utf-8'))
            email = (token_info.get('email') or '').strip().lower()
            name = (token_info.get('name') or email.split('@')[0]).strip()
            avatar = (token_info.get('picture') or '').strip()
        except Exception:
            return jsonify({"error": "Could not verify Google ID token."}), 401

    if not email or not re.match(r'^[^\s@]+@[^\s@]+\.[^\s@]+$', email):
        return jsonify({"error": "A valid Google email address is required."}), 400
    if not name:
        name = email.split('@')[0].replace('.', ' ').title()

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
    existing = cursor.fetchone()
    token = secrets.token_urlsafe(32)

    if existing:
        cursor.execute(
            "UPDATE users SET token = ?, avatar_url = COALESCE(NULLIF(?, ''), avatar_url) WHERE id = ?",
            (token, avatar, existing['id'])
        )
        conn.commit()
        user_payload = {
            "name": existing['name'] or name,
            "email": email,
            "phone": existing['phone'] or "",
            "provider": "google",
            "avatar": avatar or (existing['avatar_url'] or "")
        }
    else:
        cursor.execute("""
        INSERT INTO users (name, email, password_hash, salt, provider, avatar_url, token)
        VALUES (?, ?, '', '', 'google', ?, ?)
        """, (name, email, avatar, token))
        conn.commit()
        user_payload = {
            "name": name,
            "email": email,
            "phone": "",
            "provider": "google",
            "avatar": avatar
        }

    conn.close()
    return jsonify({
        "message": "Signed in with Google",
        "token": token,
        "user": user_payload
    })

@app.route('/api/auth/phone/send-otp', methods=['POST'])
def phone_send_otp():
    data = request.get_json() or {}
    phone = _normalize_phone(data.get('phone') or '')
    digits_only = re.sub(r'\D', '', phone)
    if len(digits_only) < 10 or len(digits_only) > 15:
        return jsonify({"error": "Please enter a valid mobile number (e.g. +91 9876543210)."}), 400

    otp = f"{secrets.randbelow(900000) + 100000}"
    code_hash = hashlib.sha256(f"{phone}:{otp}".encode('utf-8')).hexdigest()
    expires_at = time.time() + 300

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM otp_codes WHERE phone = ?", (phone,))
    cursor.execute(
        "INSERT INTO otp_codes (phone, code_hash, expires_at) VALUES (?, ?, ?)",
        (phone, code_hash, expires_at)
    )
    cursor.execute("SELECT id, name FROM users WHERE phone = ?", (phone,))
    existing = cursor.fetchone()
    conn.commit()
    conn.close()

    return jsonify({
        "message": f"6-digit verification code sent to {phone}",
        "phone": phone,
        "isExistingUser": bool(existing),
        "expiresIn": 300,
        "demoOtp": otp
    })

@app.route('/api/auth/phone/verify-otp', methods=['POST'])
def phone_verify_otp():
    data = request.get_json() or {}
    phone = _normalize_phone(data.get('phone') or '')
    otp = re.sub(r'\D', '', (data.get('otp') or '').strip())
    name = (data.get('name') or '').strip()

    if len(otp) != 6:
        return jsonify({"error": "Please enter the complete 6-digit verification code."}), 400

    code_hash = hashlib.sha256(f"{phone}:{otp}".encode('utf-8')).hexdigest()
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, code_hash, expires_at FROM otp_codes WHERE phone = ? ORDER BY id DESC LIMIT 1",
        (phone,)
    )
    row = cursor.fetchone()
    if not row or row['expires_at'] < time.time() or not secrets.compare_digest(row['code_hash'], code_hash):
        conn.close()
        return jsonify({"error": "Invalid or expired verification code. Please request a new OTP."}), 401

    cursor.execute("DELETE FROM otp_codes WHERE phone = ?", (phone,))
    cursor.execute("SELECT * FROM users WHERE phone = ?", (phone,))
    existing = cursor.fetchone()
    token = secrets.token_urlsafe(32)

    if existing:
        cursor.execute("UPDATE users SET token = ? WHERE id = ?", (token, existing['id']))
        conn.commit()
        user_payload = _serialize_user(existing)
    else:
        display_name = name or f"Traveler {phone[-4:]}"
        cursor.execute("""
        INSERT INTO users (name, email, phone, password_hash, salt, provider, token)
        VALUES (?, NULL, ?, '', '', 'phone', ?)
        """, (display_name, phone, token))
        conn.commit()
        user_payload = {
            "name": display_name,
            "email": "",
            "phone": phone,
            "provider": "phone",
            "avatar": ""
        }

    conn.close()
    return jsonify({
        "message": "Phone number verified",
        "token": token,
        "user": user_payload
    })

@app.route('/api/auth/logout', methods=['POST'])
def logout():
    data = request.get_json(silent=True) or {}
    token = (data.get('token') or '').strip()
    if token:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("UPDATE users SET token = NULL WHERE token = ?", (token,))
        conn.commit()
        conn.close()
    return jsonify({"message": "Signed out successfully"})

# Train Search & Tracking
@app.route('/api/trains/search', methods=['GET'])
def search_trains():
    origin = request.args.get('origin', '').upper()
    dest = request.args.get('dest', '').upper()

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM trains")
    rows = cursor.fetchall()
    conn.close()

    results = []
    for r in rows:
        stops = json.loads(r['stops'])
        if (r['origin'] == origin and r['dest'] == dest) or (origin in stops and dest in stops):
            results.append({
                "no": r['train_no'],
                "name": r['train_name'],
                "origin": r['origin'],
                "dest": r['dest'],
                "dep": r['dep_time'],
                "arr": r['arr_time'],
                "duration": r['duration'],
                "minFare": r['min_fare'],
                "platform": r['platform_info'],
                "type": r['train_type'],
                "stops": stops
            })
    return jsonify({"results": results, "count": len(results)})

@app.route('/api/trains/track/<train_no>', methods=['GET'])
def track_train(train_no):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM trains WHERE train_no = ?", (train_no,))
    train = cursor.fetchone()
    conn.close()

    if not train:
        return jsonify({"error": "Train not found"}), 404

    stops = json.loads(train['stops'])
    return jsonify({
        "train_no": train['train_no'],
        "name": train['train_name'],
        "origin": train['origin'],
        "dest": train['dest'],
        "scheduled_dep": train['dep_time'],
        "scheduled_arr": train['arr_time'],
        "running_status": "Running Right Time",
        "current_speed_kmh": 110,
        "platform_info": train['platform_info'],
        "stops": stops,
        "telemetry_source": "CRIS / NTES Ministry of Railways"
    })

# Chennai Metro Endpoints
@app.route('/api/metro/route', methods=['POST'])
def metro_route():
    data = request.get_json() or {}
    orig = data.get('origin', 'Anna Nagar Tower')
    dest = data.get('dest', 'Chennai International Airport')

    fare = 40
    time = 28
    interchange = "Direct Line"

    if "Airport" in orig or "Airport" in dest:
        if "Anna Nagar" in orig or "Anna Nagar" in dest:
            fare = 50
            time = 42
            interchange = "Arignar Anna Alandur (Interchange)"
        else:
            fare = 40
            time = 35
            interchange = "Direct Blue Line"

    smart_fare = round(fare * 0.8)

    return jsonify({
        "origin": orig,
        "dest": dest,
        "token_fare": fare,
        "smart_card_fare": smart_fare,
        "estimated_mins": time,
        "interchange": interchange,
        "accessibility": "100% Step-free lifts & ramps"
    })

# Weather Proxy Endpoint (Open-Meteo)
@app.route('/api/weather', methods=['GET'])
def get_weather():
    lat = request.args.get('lat', '13.0827')
    lon = request.args.get('lon', '80.2707')
    try:
        import urllib.request
        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        req = urllib.request.Request(url, headers={'User-Agent': 'RAILORA/1.0'})
        with urllib.request.urlopen(req, timeout=3) as resp:
            data = json.loads(resp.read().decode())
            return jsonify(data)
    except Exception as e:
        # Fallback offline telemetry
        return jsonify({
            "current_weather": {
                "temperature": 28.4,
                "windspeed": 12.0,
                "weathercode": 0
            },
            "source": "Cached/Offline Open-Meteo Telemetry"
        })

# Multilingual AI Assistant
@app.route('/api/ai/chat', methods=['POST'])
def ai_chat():
    data = request.get_json() or {}
    msg = data.get('message', '').lower()
    lang = data.get('language', 'en')

    reply = ""
    if "metro" in msg or "airport" in msg or "மெட்ரோ" in msg:
        if lang == 'ta':
          reply = "சென்னை சென்ட்ரலில் இருந்து விமான நிலையத்திற்கு நீல நிற மெட்ரோ வழியாக 35 நிமிடங்களில் செல்லலாம். கட்டணம் ₹40 (ஸ்மார்ட் கார்டு மூலம் ₹32)."
        elif lang == 'hi':
          reply = "चेन्नई सेंट्रल से एयरपोर्ट जाने के लिए ब्लू लाइन मेट्रो उपलब्ध है (35 मिनट, किराया ₹40, स्मार्ट कार्ड से ₹32)।"
        else:
          reply = "You can take Chennai Metro Blue Line directly from Central Metro Station to Chennai Airport in 35 minutes for ₹40 (₹32 with Smart Card)."
    elif "luggage" in msg or "limit" in msg or "லக்கேஜ்" in msg:
        if lang == 'ta':
          reply = "ரயில்வே லக்கேஜ் விதிகள்: ஏசி 3-டையர் & ஸ்லீப்பருக்கு 40 கிலோ வரை இலவசம். ஏசி 2-டையருக்கு 50 கிலோ இலவசம்."
        elif lang == 'hi':
          reply = "रेलवे सामान सीमा: स्लीपर व 3AC में 40 किग्रा, 2AC में 50 किग्रा तक सामान निःशुल्क ले जा सकते हैं।"
        else:
          reply = "Luggage allowance: 40 kg free for Sleeper and 3AC, 50 kg for 2AC, and 70 kg for 1AC."
    elif "help" in msg or "emergency" in msg or "உதவி" in msg or "मदद" in msg:
        reply = "24x7 Verified Helplines: Railway 139 | GRP Police 1512 | Women Safety 1090/182 | Chennai Metro 1860-425-1515 | Emergency 112."
    else:
        if lang == 'ta':
          reply = "ரயில்வே உதவிக்கு 139 எண்ணை அழைக்கலாம். சென்ட்ரல் நிலையத்தில் பேட்டரி வண்டி, எஸ்கலேட்டர் மற்றும் கிளாக் ரூம் 24 மணி நேரமும் செயல்படுகின்றன."
        elif lang == 'hi':
          reply = "रेलवे सहायता के लिए 139 पर कॉल करें। चेन्नई सेंट्रल पर बैटरी कार, एस्केलेटर व क्लॉक रूम 24 घंटे उपलब्ध हैं।"
        else:
          reply = "Battery buggies for seniors and wheelchair assistance are available 24x7 at Chennai Central (MAS PF 1) and Egmore. For railway queries, dial 139."

    return jsonify({
        "reply": reply,
        "language": lang
    })

# User Saved Journeys
@app.route('/api/journeys', methods=['GET', 'POST'])
def handle_journeys():
    conn = get_db()
    cursor = conn.cursor()

    if request.method == 'POST':
        data = request.get_json() or {}
        email = data.get('email', 'guest@railora.app')
        no = data.get('train_no', '')
        name = data.get('train_name', '')
        orig = data.get('origin', '')
        dest = data.get('dest', '')
        fare = data.get('fare', 0)
        date = data.get('travel_date', '2026-11-20')
        notes = data.get('notes', '')

        cursor.execute("""
        INSERT INTO saved_journeys (user_email, train_no, train_name, origin, dest, fare, travel_date, notes)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (email, no, name, orig, dest, fare, date, notes))
        conn.commit()
        new_id = cursor.lastrowid
        conn.close()
        return jsonify({"message": "Journey saved", "id": new_id}), 201

    email = request.args.get('email', 'guest@railora.app')
    cursor.execute("SELECT * FROM saved_journeys WHERE user_email = ? ORDER BY id DESC", (email,))
    rows = cursor.fetchall()
    conn.close()

    items = [dict(r) for r in rows]
    return jsonify({"journeys": items, "count": len(items)})

# Initialize SQLite tables on WSGI import (safe for Vercel /tmp)
try:
    init_db()
except Exception:
    pass

if __name__ == '__main__':
    init_db()
    port = int(os.environ.get('PORT', 5000))
    host = os.environ.get('HOST', '0.0.0.0')
    print(f"Starting RAILORA Server on http://{host}:{port}")
    app.run(host=host, port=port, debug=False)
