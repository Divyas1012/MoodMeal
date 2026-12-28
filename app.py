# app.py
from flask import Flask, render_template, request, redirect, url_for, jsonify, flash, session
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from recommender import FoodRecommender
from dishes_data import get_all_dishes, MOOD_DISH_ORDER
import os
import json
from datetime import datetime
import requests
from dotenv import load_dotenv

load_dotenv()

# Try to import face detector, with fallback
try:
    from face_detector import FaceDetector
    face_detector = FaceDetector()
    FACE_DETECTION_AVAILABLE = True
except ImportError as e:
    print(f"Face detector import failed: {e}")
    FACE_DETECTION_AVAILABLE = False
    class DummyFaceDetector:
        def detect_emotion(self, image_file):
            import random
            emotions = ['happy', 'sad', 'exhausted', 'relaxed', 'crying', 'neutral']
            return random.choice(emotions)

        def combine_emotions(self, face_emotion, voice_emotion):
            return face_emotion or voice_emotion or 'neutral'

    face_detector = DummyFaceDetector()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY') or 'moodmeal-dev-secret-change-in-production'
_env_db = (os.environ.get('DATABASE_URL') or '').strip()
if _env_db and not _env_db.startswith('sqlite:///database/'):
    app.config['SQLALCHEMY_DATABASE_URI'] = _env_db
else:
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///moodmeal.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Initialize services
food_recommender = FoodRecommender()

# Database Models
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    diet_type = db.Column(db.String(50), default='none')
    allergies = db.Column(db.String(200))
    preferences = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class MoodDetection(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    mood = db.Column(db.String(50), nullable=False)
    detection_type = db.Column(db.String(20))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class FoodHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    food_name = db.Column(db.String(100), nullable=False)
    mood = db.Column(db.String(50))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    restaurant_name = db.Column(db.String(100), nullable=False)
    food_name = db.Column(db.String(100), nullable=False)
    status = db.Column(db.String(50), default='pending')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class UserMeta(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), unique=True, nullable=False)
    phone = db.Column(db.String(30), default='')
    default_address = db.Column(db.String(300), default='12th Main Road, Indiranagar, Bengaluru 560038')
    ad_personalization = db.Column(db.Boolean, default=True)
    email_promos = db.Column(db.Boolean, default=True)
    order_sms = db.Column(db.Boolean, default=True)

def get_or_create_meta(user_id):
    meta = UserMeta.query.filter_by(user_id=user_id).first()
    if not meta:
        meta = UserMeta(user_id=user_id)
        db.session.add(meta)
        db.session.commit()
    return meta

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# --- Stitch Design Catalog ---
MOOD_OPTIONS = [
    {'key': 'happy', 'label': 'Happy', 'heading': 'Matched to keep your energy bright'},
    {'key': 'sad', 'label': 'Sad', 'heading': 'Matched to lift your spirits gently'},
    {'key': 'exhausted', 'label': 'Exhausted', 'heading': 'Matched to recharge low energy'},
    {'key': 'relaxed', 'label': 'Relaxed', 'heading': 'Matched for calm, easy dining'},
    {'key': 'crying', 'label': 'Crying', 'heading': 'Warm comfort for hard moments'},
    {'key': 'neutral', 'label': 'Neutral', 'heading': 'Balanced meals for steady focus'},
]

MOOD_LABEL_MAP = {m['key']: m['label'] for m in MOOD_OPTIONS}

LEGACY_MOOD_MAP = {
    'overwhelmed': 'sad',
    'anxious': 'sad',
    'low-energy': 'exhausted',
    'tired': 'exhausted',
    'restless': 'neutral',
    'angry': 'sad',
    'need-focus': 'neutral',
    'cozy-calm': 'relaxed',
    'fearful': 'crying',
    'disgusted': 'neutral',
    'surprised': 'happy',
}

IMG_RAMEN = '/static/image/food/picy_ramen.jpg'
IMG_TURMERIC = '/static/image/food/healthy_bowl.jpg'
IMG_OATS = '/static/image/food/mac_cheese.jpeg'

MEAL_CATALOG = get_all_dishes()

# Real Bangalore hotels/kitchens with coordinates & phone numbers
DEFAULT_BLR_LAT = 12.9716
DEFAULT_BLR_LNG = 77.5946

KITCHENS_CATALOG = [
    {
        'name': 'MTR — Lalbagh Road',
        'area': 'Lalbagh Road, Bengaluru',
        'address': '14, Lalbagh Road, Mavalli, Bengaluru, Karnataka 560004',
        'phone': '+91 80 2222 0022',
        'lat': 12.9552,
        'lng': 77.5855,
        'badge': 'Iconic',
        'distance': '1.8 km',
        'distance_val': 1.8,
        'eta': '20–25 min',
        'eta_val': 20,
        'rating': 4.8,
        'reviews': 12400,
        'price': 260,
        'description': 'Classic heritage Bangalore kitchen known for warm comforting meals and quick service.',
        'primary': True,
    },
    {
        'name': 'Truffles — Indiranagar',
        'area': 'Indiranagar, Bengaluru',
        'address': '93/A, 100 Feet Road, Indiranagar, Bengaluru, Karnataka 560038',
        'phone': '+91 80 4146 6565',
        'lat': 12.9719,
        'lng': 77.6412,
        'badge': 'Popular',
        'distance': '2.4 km',
        'distance_val': 2.4,
        'eta': '22–28 min',
        'eta_val': 22,
        'rating': 4.7,
        'reviews': 9800,
        'price': 310,
        'description': 'Lively Indiranagar favorite serving hearty comfort bowls, pastas, and warm desserts.',
        'primary': False,
    },
    {
        'name': 'Meghana Foods — Koramangala',
        'area': 'Koramangala, Bengaluru',
        'address': '124, 1st A Cross Road, 5th Block, Koramangala, Bengaluru, Karnataka 560095',
        'phone': '+91 80 4094 5555',
        'lat': 12.9352,
        'lng': 77.6245,
        'badge': None,
        'distance': '3.1 km',
        'distance_val': 3.1,
        'eta': '25–30 min',
        'eta_val': 25,
        'rating': 4.6,
        'reviews': 15200,
        'price': 340,
        'description': 'Beloved Bangalore dining spot serving freshly cooked hot meals across the city.',
        'primary': False,
    },
    {
        'name': 'Sante Spa Cuisine — Indiranagar',
        'area': 'Indiranagar, Bengaluru',
        'address': '151, 2nd Cross, 12th Main, Indiranagar, Bengaluru, Karnataka 560038',
        'phone': '+91 80 4370 6767',
        'lat': 12.9700,
        'lng': 77.6380,
        'badge': 'Healthy',
        'distance': '2.1 km',
        'distance_val': 2.1,
        'eta': '22–26 min',
        'eta_val': 22,
        'rating': 4.8,
        'reviews': 3200,
        'price': 350,
        'description': 'Calm garden cafe in Indiranagar crafting nourishing bowls, smoothies, and light meals.',
        'primary': False,
    },
    {
        'name': 'Vidyarthi Bhavan — Basavanagudi',
        'area': 'Gandhi Bazaar, Bengaluru',
        'address': '32, Gandhi Bazaar Main Road, Basavanagudi, Bengaluru, Karnataka 560004',
        'phone': '+91 80 2667 7588',
        'lat': 12.9450,
        'lng': 77.5713,
        'badge': 'Top rated',
        'distance': '2.9 km',
        'distance_val': 2.9,
        'eta': '25–32 min',
        'eta_val': 25,
        'rating': 4.9,
        'reviews': 18600,
        'price': 210,
        'description': 'Legendary South Bengaluru eatery serving warm, soul-soothing classics since 1943.',
        'primary': False,
    },
]

def _haversine_km(lat1, lng1, lat2, lng2):
    from math import radians, sin, cos, sqrt, atan2
    r = 6371.0
    dlat = radians(lat2 - lat1)
    dlng = radians(lng2 - lng1)
    a = sin(dlat / 2) ** 2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlng / 2) ** 2
    return round(2 * r * atan2(sqrt(a), sqrt(1 - a)), 1)

def get_kitchens_near(user_lat=None, user_lng=None):
    lat = float(user_lat) if user_lat is not None else DEFAULT_BLR_LAT
    lng = float(user_lng) if user_lng is not None else DEFAULT_BLR_LNG
    items = []
    for k in KITCHENS_CATALOG:
        copy = dict(k)
        dist_km = _haversine_km(lat, lng, k['lat'], k['lng'])
        copy['distance_val'] = dist_km
        copy['distance'] = f'{dist_km:.1f} km'
        items.append(copy)
    items.sort(key=lambda x: x['distance_val'])
    for i, item in enumerate(items):
        item['primary'] = (i == 0)
        if i == 0:
            item['badge'] = 'Nearest'
    return items, lat, lng

def normalize_mood(mood):
    if not mood:
        return 'neutral'
    mood_low = mood.lower().strip()
    if mood_low in LEGACY_MOOD_MAP:
        return LEGACY_MOOD_MAP[mood_low]
    if any(m['key'] == mood_low for m in MOOD_OPTIONS):
        return mood_low
    return 'neutral'

def get_meals_for_mood(mood_key):
    ordered_names = MOOD_DISH_ORDER.get(mood_key, [])
    by_name = {m['name']: m for m in MEAL_CATALOG}
    if ordered_names:
        matches = [by_name[n] for n in ordered_names if n in by_name]
        if matches:
            return matches
    matches = [m for m in MEAL_CATALOG if mood_key in m['moods']]
    return matches if matches else MEAL_CATALOG[:15]

def get_meal_by_name(name):
    if name:
        raw = name.strip()
        # Handle cart summary strings like "2× Pani Puri, 1× Masala Dosa"
        primary = raw.split(',')[0].strip()
        if '× ' in primary:
            primary = primary.split('× ', 1)[1].strip()
        elif 'x ' in primary and primary.split('x ', 1)[0].isdigit():
            primary = primary.split('x ', 1)[1].strip()
        for candidate in (raw.lower(), primary.lower()):
            for meal in MEAL_CATALOG:
                if meal['name'].lower() == candidate or meal['slug'] == candidate:
                    return meal
    return MEAL_CATALOG[0]

def get_kitchen_by_name(name):
    if name:
        name_low = name.lower().strip()
        for k in KITCHENS_CATALOG:
            if k['name'].lower() == name_low:
                return k
    return KITCHENS_CATALOG[0]

ORDER_STEPS = [
    {'key': 'placed', 'label': 'Order received', 'detail': 'The hotel has confirmed your order.'},
    {'key': 'preparing', 'label': 'Preparing in kitchen', 'detail': 'Freshly cooked to match your mood.'},
    {'key': 'picked_up', 'label': 'Picked up', 'detail': 'Courier is heading out from the hotel.'},
    {'key': 'on_the_way', 'label': 'On the way', 'detail': 'Almost at your door — keep an eye out.'},
    {'key': 'delivered', 'label': 'Delivered', 'detail': 'Received by customer. Enjoy your meal!'},
]

def get_step_index(status):
    keys = [s['key'] for s in ORDER_STEPS]
    if status in ('confirmed', 'pending'):
        return 0
    if status in keys:
        return keys.index(status)
    return 0

def analyze_voice_with_gemini(text):
    api_key = os.environ.get('GEMINI_API_KEY', '').strip()
    if not api_key or not (text or '').strip():
        return None
    prompt = (
        f"Classify the user's emotional state from what they said: \"{text.strip()}\". "
        "Respond ONLY with valid JSON containing:\n"
        "  \"emotion\": strictly ONE of \"happy\", \"sad\", \"exhausted\", \"relaxed\", \"crying\", \"neutral\",\n"
        "  \"confidence\": integer between 0 and 100,\n"
        "  \"reason\": brief 1-sentence explanation."
    )
    payload = {
        'contents': [{'parts': [{'text': prompt}]}],
        'generationConfig': {'temperature': 0.1, 'responseMimeType': 'application/json'},
    }
    for model in ('gemini-2.0-flash', 'gemini-1.5-flash'):
        try:
            url = f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}'
            resp = requests.post(url, json=payload, timeout=12)
            if resp.status_code != 200:
                continue
            raw_text = resp.json()['candidates'][0]['content']['parts'][0]['text'].strip()
            parsed = json.loads(raw_text)
            emotion = str(parsed.get('emotion', 'neutral')).lower().strip()
            if emotion not in MOOD_LABEL_MAP:
                emotion = 'neutral'
            return {
                'mood': emotion,
                'confidence': int(max(0, min(100, parsed.get('confidence', 85)))),
                'reason': str(parsed.get('reason', '')).strip(),
                'engine': 'gemini',
            }
        except Exception as e:
            print(f'Gemini voice ({model}) error: {e}')
            continue
    return None

def analyze_voice_transcript(text):
    t = (text or '').lower()
    if any(w in t for w in ['cry', 'crying', 'tears', 'sob', 'heartbreak', 'devastat', 'breakdown']):
        return 'crying'
    if any(w in t for w in ['sad', 'down', 'unhappy', 'upset', 'lonely', 'blue', 'hurt', 'depress']):
        return 'sad'
    if any(w in t for w in ['exhaust', 'tired', 'sleepy', 'drain', 'fatigue', 'worn out', 'weak', 'no energy']):
        return 'exhausted'
    if any(w in t for w in ['relax', 'calm', 'cozy', 'chill', 'peace', 'rest', 'easy', 'comfortable']):
        return 'relaxed'
    if any(w in t for w in ['happy', 'great', 'good', 'excited', 'joy', 'smile', 'awesome', 'amazing', 'cheerful']):
        return 'happy'
    return 'neutral'

def get_guest_orders():
    return session.get('guest_orders', {})

def save_guest_order(order_dict):
    orders = dict(session.get('guest_orders', {}))
    orders[str(order_dict['id'])] = order_dict
    session['guest_orders'] = orders
    session.modified = True

# --- Persistent Session Cart Helpers ---
DELIVERY_FEE = 39

def get_cart_items():
    raw = session.get('cart', [])
    if not isinstance(raw, list):
        return []
    cleaned = []
    by_name = {m['name'].lower(): m for m in MEAL_CATALOG}
    for entry in raw:
        if not isinstance(entry, dict):
            continue
        name = str(entry.get('name', '')).strip()
        if not name:
            continue
        try:
            qty = max(1, min(20, int(entry.get('qty', 1))))
        except (TypeError, ValueError):
            qty = 1
        meal = by_name.get(name.lower())
        cleaned.append({
            'name': meal['name'] if meal else name,
            'price': int(meal['price'] if meal else entry.get('price', 140)),
            'image': meal['image'] if meal else entry.get('image', '/static/image/food/healthy_bowl.jpg'),
            'alt': meal['name'] if meal else name,
            'tag': meal['tag'] if meal else entry.get('tag', ''),
            'short_desc': meal['short_desc'] if meal else entry.get('short_desc', ''),
            'kitchen': str(entry.get('kitchen') or (meal['restaurant'] if meal else KITCHENS_CATALOG[0]['name'])),
            'qty': qty,
        })
    return cleaned

def save_cart_items(items):
    session['cart'] = [
        {
            'name': it['name'],
            'price': int(it['price']),
            'kitchen': it.get('kitchen', KITCHENS_CATALOG[0]['name']),
            'qty': max(1, min(20, int(it['qty']))),
        }
        for it in items
        if int(it.get('qty', 0)) > 0
    ]
    session.modified = True

def build_cart_summary(items=None):
    if items is None:
        items = get_cart_items()
    total_qty = sum(it['qty'] for it in items)
    subtotal = sum(int(it['price']) * int(it['qty']) for it in items)
    delivery_fee = DELIVERY_FEE if items else 0
    tax = round(subtotal * 0.05) if items else 0
    total = int(subtotal + delivery_fee + tax)
    return {
        'items': items,
        'total_qty': total_qty,
        'subtotal': subtotal,
        'delivery_fee': delivery_fee,
        'tax': tax,
        'total': total,
    }

def add_to_session_cart(food_name, qty=1, kitchen_name=None, increment_if_exists=True):
    meal = get_meal_by_name(food_name)
    items = get_cart_items()
    kitchen = kitchen_name or session.get('cart_kitchen') or meal['restaurant']
    if kitchen_name:
        session['cart_kitchen'] = kitchen_name
    try:
        add_qty = max(1, min(20, int(qty)))
    except (TypeError, ValueError):
        add_qty = 1
    found = False
    for it in items:
        if it['name'].lower() == meal['name'].lower():
            if increment_if_exists:
                it['qty'] = min(20, it['qty'] + add_qty)
            if kitchen_name:
                it['kitchen'] = kitchen_name
            found = True
            break
    if not found:
        items.append({
            'name': meal['name'],
            'price': int(meal['price']),
            'image': meal['image'],
            'alt': meal['name'],
            'tag': meal['tag'],
            'short_desc': meal['short_desc'],
            'kitchen': kitchen,
            'qty': add_qty,
        })
    save_cart_items(items)
    return build_cart_summary(items)

def get_available_meals_payload():
    return [
        {
            'name': m['name'],
            'price': int(m['price']),
            'image': m['image'],
            'tag': m['tag'],
            'short_desc': m['short_desc'],
            'moods': m['moods'],
        }
        for m in MEAL_CATALOG
    ]

@app.context_processor
def inject_cart_globals():
    try:
        items = session.get('cart', []) if session else []
        count = sum(max(0, int(it.get('qty', 0))) for it in items if isinstance(it, dict))
    except Exception:
        count = 0
    return {'cart_count': count}

# --- Routes ---
@app.route('/')
def landing():
    by_name = {m['name']: m for m in MEAL_CATALOG}
    featured = [
        by_name.get('Masala Dosa') or MEAL_CATALOG[0],
        by_name.get('Pani Puri') or MEAL_CATALOG[1],
        by_name.get('Gulab Jamun') or MEAL_CATALOG[2],
    ]
    showcase = [
        {'meal': by_name.get('Chicken Biryani') or MEAL_CATALOG[0], 'mood': 'Happy'},
        {'meal': by_name.get('Hot Chocolate') or MEAL_CATALOG[1], 'mood': 'Sad'},
        {'meal': by_name.get('Idli with Sambar') or MEAL_CATALOG[2], 'mood': 'Exhausted'},
        {'meal': by_name.get('Curd Rice') or MEAL_CATALOG[3], 'mood': 'Relaxed'},
    ]
    return render_template('landing.html', featured_meals=featured, showcase_meals=showcase)

@app.route('/home')
@login_required
def index():
    selected_mood = normalize_mood(request.args.get('mood', 'happy'))
    meals = get_meals_for_mood(selected_mood)
    all_mood_meals = {
        m['key']: get_meals_for_mood(m['key']) for m in MOOD_OPTIONS
    }
    mood_headings = {m['key']: m['heading'] for m in MOOD_OPTIONS}
    return render_template(
        'index.html',
        mood_options=MOOD_OPTIONS,
        selected_mood=selected_mood,
        meals=meals,
        all_mood_meals=all_mood_meals,
        mood_headings=mood_headings,
        mood_label=MOOD_LABEL_MAP.get(selected_mood, 'Overwhelmed'),
    )

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    if request.method == 'POST':
        email = (request.form.get('email') or '').strip().lower()
        password = request.form.get('password') or ''

        user = User.query.filter_by(email=email).first()
        if user and check_password_hash(user.password_hash, password):
            # Clear any previous session state so users never share data
            session.clear()
            login_user(user)
            return redirect(url_for('index'))

        return render_template('login.html', error='Invalid email or password')

    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    if request.method == 'POST':
        username = (request.form.get('username') or '').strip()
        email = (request.form.get('email') or '').strip().lower()
        phone = (request.form.get('phone') or '').strip()
        password = request.form.get('password') or ''

        if User.query.filter_by(email=email).first():
            return render_template('signup.html', error='Email already exists')

        if User.query.filter_by(username=username).first():
            return render_template('signup.html', error='Username already exists')

        user = User(
            username=username,
            email=email,
            password_hash=generate_password_hash(password)
        )

        db.session.add(user)
        db.session.commit()

        meta = UserMeta(user_id=user.id, phone=phone)
        db.session.add(meta)
        db.session.commit()

        # Start a completely fresh isolated session for the new user
        session.clear()
        login_user(user)
        return redirect(url_for('index'))

    return render_template('signup.html')

@app.route('/dashboard')
@login_required
def dashboard():
    mood_count = MoodDetection.query.filter_by(user_id=current_user.id).count()
    food_count = FoodHistory.query.filter_by(user_id=current_user.id).count()
    order_count = Order.query.filter_by(user_id=current_user.id).count()
    recent_orders = Order.query.filter_by(user_id=current_user.id).order_by(Order.created_at.desc()).limit(5).all()
    recent_moods = MoodDetection.query.filter_by(user_id=current_user.id).order_by(MoodDetection.created_at.desc()).limit(5).all()

    return render_template(
        'dashboard.html',
        mood_count=mood_count,
        food_count=food_count,
        order_count=order_count,
        recent_orders=recent_orders,
        recent_moods=recent_moods,
    )

@app.route('/detect-mood')
@login_required
def detect_mood():
    return render_template('detect_mood.html', face_detection_available=FACE_DETECTION_AVAILABLE)

@app.route('/detect-mood-camera', methods=['POST'])
@login_required
def detect_mood_camera():
    try:
        if 'image' not in request.files:
            return jsonify({'success': False, 'error': 'No image provided'})

        image_file = request.files['image']
        if image_file.filename == '':
            return jsonify({'success': False, 'error': 'No image selected'})

        result = face_detector.detect_emotion_details(image_file)
        if not result.get('success'):
            return jsonify({
                'success': False,
                'face_found': result.get('face_found', False),
                'error': result.get('error', 'No face detected. Please try again.'),
            }), 200

        normalized = normalize_mood(result['emotion'])
        confidence = result.get('confidence', 0)

        if current_user.is_authenticated:
            mood_detection = MoodDetection(
                user_id=current_user.id,
                mood=normalized,
                detection_type='camera'
            )
            db.session.add(mood_detection)
            db.session.commit()

        return jsonify({
            'success': True,
            'face_found': True,
            'mood': normalized,
            'label': MOOD_LABEL_MAP.get(normalized, normalized.title()),
            'confidence': confidence,
            'reason': result.get('reason', ''),
            'engine': result.get('engine', 'opencv'),
            'scores': result.get('scores', {}),
            'face_detection_available': FACE_DETECTION_AVAILABLE
        })

    except Exception as e:
        print(f"Mood detection error: {e}")
        return jsonify({'success': False, 'error': str(e)})

@app.route('/detect-mood-voice', methods=['POST'])
@login_required
def detect_mood_voice():
    try:
        transcript = ''
        if request.is_json:
            transcript = (request.get_json() or {}).get('transcript', '')
        else:
            transcript = request.form.get('transcript', '')

        confidence = None
        reason = ''
        engine = 'keyword'
        if transcript.strip():
            gem = analyze_voice_with_gemini(transcript)
            if gem:
                normalized = gem['mood']
                confidence = gem['confidence']
                reason = gem['reason']
                engine = 'gemini'
            else:
                normalized = analyze_voice_transcript(transcript)
        else:
            normalized = 'neutral'
            reason = 'No speech transcript captured — defaulting to neutral.'

        if current_user.is_authenticated:
            mood_detection = MoodDetection(
                user_id=current_user.id,
                mood=normalized,
                detection_type='voice'
            )
            db.session.add(mood_detection)
            db.session.commit()

        return jsonify({
            'success': True,
            'mood': normalized,
            'label': MOOD_LABEL_MAP.get(normalized, normalized.title()),
            'confidence': confidence,
            'reason': reason,
            'engine': engine,
            'transcript': transcript,
        })
    except Exception as e:
        print(f"Voice mood detection error: {e}")
        return jsonify({'success': False, 'error': str(e)})

@app.route('/search')
@login_required
def search_food():
    query = request.args.get('q', '').strip()
    q_low = query.lower()
    if q_low:
        results = [
            m for m in MEAL_CATALOG
            if q_low in m['name'].lower()
            or q_low in m['description'].lower()
            or q_low in m['short_desc'].lower()
            or q_low in m['tag'].lower()
            or q_low in m['restaurant'].lower()
            or any(q_low in mood for mood in m['moods'])
        ]
    else:
        results = MEAL_CATALOG

    return render_template('search.html', query=query, results=results)

@app.route('/recommendations')
@login_required
def recommendations():
    raw_mood = request.args.get('mood', 'overwhelmed')
    mood = normalize_mood(raw_mood)
    source = request.args.get('source', 'manual')
    meals = get_meals_for_mood(mood)

    return render_template(
        'recommendations.html',
        recommendations=meals,
        mood=mood,
        mood_label=MOOD_LABEL_MAP.get(mood, 'Overwhelmed'),
        source=source,
    )

@app.route('/restaurants')
@login_required
def restaurants():
    food_name = request.args.get('food', 'Masala Dosa')
    mood = normalize_mood(request.args.get('mood', 'happy'))
    user_lat = request.args.get('lat')
    user_lng = request.args.get('lng')
    meal = get_meal_by_name(food_name)
    kitchens, center_lat, center_lng = get_kitchens_near(user_lat, user_lng)

    return render_template(
        'restaurants.html',
        kitchens=kitchens,
        meal=meal,
        food_name=meal['name'],
        mood=mood,
        mood_label=MOOD_LABEL_MAP.get(mood, 'Happy'),
        center_lat=center_lat,
        center_lng=center_lng,
    )

@app.route('/cart')
@login_required
def cart_page():
    # Optional quick-add from links like /cart?add=Pani+Puri&kitchen=...&mood=happy
    add_food = request.args.get('add', '').strip()
    kitchen_name = request.args.get('kitchen', '').strip() or None
    mood = normalize_mood(request.args.get('mood', session.get('last_mood', 'happy')))
    session['last_mood'] = mood
    if add_food:
        add_to_session_cart(add_food, qty=1, kitchen_name=kitchen_name, increment_if_exists=True)
        return redirect(url_for('cart_page', mood=mood))

    summary = build_cart_summary()
    kitchen_selected = session.get('cart_kitchen') or (summary['items'][0]['kitchen'] if summary['items'] else KITCHENS_CATALOG[0]['name'])
    kitchen = get_kitchen_by_name(kitchen_selected)
    return render_template(
        'cart.html',
        cart=summary,
        kitchen=kitchen,
        mood=mood,
        mood_label=MOOD_LABEL_MAP.get(mood, 'Happy'),
        available_meals=get_available_meals_payload(),
    )

@app.route('/api/cart', methods=['GET'])
@login_required
def api_get_cart():
    return jsonify({'success': True, **build_cart_summary()})

@app.route('/api/cart/add', methods=['POST'])
@login_required
def api_cart_add():
    data = request.get_json() or {}
    food_name = (data.get('food_name') or data.get('name') or '').strip()
    if not food_name:
        return jsonify({'success': False, 'error': 'Food name required'}), 400
    qty = data.get('qty', 1)
    kitchen_name = (data.get('kitchen') or '').strip() or None
    summary = add_to_session_cart(food_name, qty=qty, kitchen_name=kitchen_name, increment_if_exists=True)
    return jsonify({'success': True, **summary})

@app.route('/api/cart/update', methods=['POST'])
@login_required
def api_cart_update():
    data = request.get_json() or {}
    food_name = (data.get('food_name') or data.get('name') or '').strip()
    if not food_name:
        return jsonify({'success': False, 'error': 'Food name required'}), 400
    try:
        new_qty = int(data.get('qty', 1))
    except (TypeError, ValueError):
        return jsonify({'success': False, 'error': 'Invalid quantity'}), 400

    items = get_cart_items()
    if new_qty <= 0:
        items = [it for it in items if it['name'].lower() != food_name.lower()]
    else:
        clamped = min(20, new_qty)
        found = False
        for it in items:
            if it['name'].lower() == food_name.lower():
                it['qty'] = clamped
                found = True
                break
        if not found:
            summary = add_to_session_cart(food_name, qty=clamped)
            return jsonify({'success': True, **summary})
    save_cart_items(items)
    return jsonify({'success': True, **build_cart_summary(items)})

@app.route('/api/cart/remove', methods=['POST'])
@login_required
def api_cart_remove():
    data = request.get_json() or {}
    food_name = (data.get('food_name') or data.get('name') or '').strip()
    items = [it for it in get_cart_items() if it['name'].lower() != food_name.lower()]
    save_cart_items(items)
    return jsonify({'success': True, **build_cart_summary(items)})

@app.route('/api/cart/clear', methods=['POST'])
@login_required
def api_cart_clear():
    save_cart_items([])
    return jsonify({'success': True, **build_cart_summary([])})

@app.route('/checkout')
@login_required
def checkout():
    food_param = (request.args.get('food') or '').strip()
    kitchen_param = (request.args.get('kitchen') or '').strip() or None
    mood = normalize_mood(request.args.get('mood', session.get('last_mood', 'happy')))
    session['last_mood'] = mood

    if food_param:
        # Preserve existing cart items — only ensure this dish is included
        add_to_session_cart(food_param, qty=1, kitchen_name=kitchen_param, increment_if_exists=False)
    elif kitchen_param:
        session['cart_kitchen'] = kitchen_param

    summary = build_cart_summary()
    if summary['items']:
        primary_item = summary['items'][0]
        meal = get_meal_by_name(primary_item['name'])
        kitchen_name = kitchen_param or session.get('cart_kitchen') or primary_item['kitchen']
    else:
        meal = get_meal_by_name('Masala Dosa')
        kitchen_name = kitchen_param or session.get('cart_kitchen') or KITCHENS_CATALOG[0]['name']

    kitchen = get_kitchen_by_name(kitchen_name)
    meta = get_or_create_meta(current_user.id)

    return render_template(
        'checkout.html',
        meal=meal,
        kitchen=kitchen,
        mood=mood,
        mood_label=MOOD_LABEL_MAP.get(mood, 'Happy'),
        unit_price=meal['price'],
        delivery_fee=DELIVERY_FEE,
        tax=summary['tax'],
        total=summary['total'],
        initial_cart=summary['items'],
        available_meals=get_available_meals_payload(),
        default_address=meta.default_address or '12th Main Road, Indiranagar, Bengaluru 560038',
        user_phone=meta.phone or '',
        center_lat=DEFAULT_BLR_LAT,
        center_lng=DEFAULT_BLR_LNG,
    )

@app.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    meta = get_or_create_meta(current_user.id)
    active_tab = request.args.get('tab', 'account')

    if request.method == 'POST':
        form_type = request.form.get('form_type', 'account')
        try:
            if form_type == 'ads':
                meta.ad_personalization = request.form.get('ad_personalization') == 'on'
                meta.email_promos = request.form.get('email_promos') == 'on'
                meta.order_sms = request.form.get('order_sms') == 'on'
                db.session.commit()
                flash('Ad & privacy settings saved!', 'success')
                return redirect(url_for('profile', tab='ads'))
            else:
                new_username = (request.form.get('username') or '').strip()
                if new_username and new_username != current_user.username:
                    if not User.query.filter_by(username=new_username).first():
                        current_user.username = new_username
                current_user.diet_type = request.form.get('diet_type', 'none')
                current_user.allergies = request.form.get('allergies', '')
                current_user.preferences = request.form.get('preferences', '')
                meta.phone = (request.form.get('phone') or '').strip()
                meta.default_address = (request.form.get('default_address') or '').strip()
                db.session.commit()
                flash('Profile updated successfully!', 'success')
                return redirect(url_for('profile', tab='account'))
        except Exception as e:
            db.session.rollback()
            flash('Error updating profile. Please try again.', 'error')
            print(f"Profile update error: {e}")

    try:
        mood_count = MoodDetection.query.filter_by(user_id=current_user.id).count()
        food_count = FoodHistory.query.filter_by(user_id=current_user.id).count()
        order_count = Order.query.filter_by(user_id=current_user.id).count()
        orders = Order.query.filter_by(user_id=current_user.id).order_by(Order.created_at.desc()).all()
        mood_history = MoodDetection.query.filter_by(user_id=current_user.id).order_by(MoodDetection.created_at.desc()).limit(20).all()
        food_history = FoodHistory.query.filter_by(user_id=current_user.id).order_by(FoodHistory.created_at.desc()).limit(20).all()
    except Exception as e:
        print(f"Error getting statistics: {e}")
        mood_count = food_count = order_count = 0
        orders = mood_history = food_history = []

    return render_template(
        'profile.html',
        meta=meta,
        active_tab=active_tab,
        mood_count=mood_count,
        food_count=food_count,
        order_count=order_count,
        orders=orders,
        mood_history=mood_history,
        food_history=food_history,
    )

@app.route('/order', methods=['POST'])
@login_required
def place_order():
    data = request.get_json() or {}
    restaurant_name = data.get('restaurant_name', KITCHENS_CATALOG[0]['name'])
    items = data.get('items') or []
    if items and isinstance(items, list):
        parts = []
        for it in items:
            try:
                q = max(1, int(it.get('qty', 1)))
            except (TypeError, ValueError):
                q = 1
            nm = str(it.get('name', '')).strip()
            if nm:
                parts.append(f'{q}× {nm}' if q > 1 else nm)
        food_name = ', '.join(parts) if parts else data.get('food_name', 'Masala Dosa')
    else:
        food_name = data.get('food_name', 'Masala Dosa')
    food_name = food_name[:100]
    mood = normalize_mood(data.get('mood', 'neutral'))

    try:
        order = Order(
            user_id=current_user.id,
            restaurant_name=restaurant_name,
            food_name=food_name,
            status='placed',
        )
        db.session.add(order)
        db.session.add(FoodHistory(
            user_id=current_user.id,
            food_name=food_name,
            mood=mood,
        ))
        db.session.commit()
        save_cart_items([])
        return jsonify({
            'success': True,
            'order_id': order.id,
            'saved': True,
            'track_url': url_for('track_order', order_ref=str(order.id)),
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

def _load_order_info(order_ref):
    if str(order_ref).startswith('g'):
        go = get_guest_orders().get(str(order_ref))
        if not go:
            return None, False
        meal = get_meal_by_name(go['food_name'])
        kitchen = get_kitchen_by_name(go['restaurant_name'])
        return {
            'id': go['id'],
            'food_name': go['food_name'],
            'restaurant_name': go['restaurant_name'],
            'status': go.get('status', 'placed'),
            'eta': go.get('eta', kitchen['eta']),
            'distance': go.get('distance', kitchen['distance']),
            'created_at': go.get('created_at', 'Just now'),
            'meal': meal,
            'kitchen': kitchen,
        }, True

    try:
        oid = int(order_ref)
    except ValueError:
        return None, False
    order = Order.query.get(oid)
    if not order:
        return None, False
    if current_user.is_authenticated and order.user_id != current_user.id:
        return None, False
    meal = get_meal_by_name(order.food_name)
    kitchen = get_kitchen_by_name(order.restaurant_name)
    return {
        'id': order.id,
        'food_name': order.food_name,
        'restaurant_name': order.restaurant_name,
        'status': order.status or 'placed',
        'eta': kitchen['eta'],
        'distance': kitchen['distance'],
        'created_at': order.created_at.strftime('%Y-%m-%d %H:%M') if order.created_at else 'Just now',
        'meal': meal,
        'kitchen': kitchen,
    }, False

@app.route('/track')
@login_required
def track_latest():
    latest = Order.query.filter_by(user_id=current_user.id).order_by(Order.created_at.desc()).first()
    if latest:
        return redirect(url_for('track_order', order_ref=str(latest.id)))
    return render_template('track.html', order=None, steps=ORDER_STEPS, step_index=0)

@app.route('/track/<order_ref>')
@login_required
def track_order(order_ref):
    info, is_guest = _load_order_info(order_ref)
    if not info or is_guest:
        return render_template('track.html', order=None, steps=ORDER_STEPS, step_index=0)
    step_idx = get_step_index(info['status'])
    return render_template('track.html', order=info, steps=ORDER_STEPS, step_index=step_idx)

@app.route('/api/order/<order_ref>/advance', methods=['POST'])
@login_required
def advance_order_status(order_ref):
    target_status = (request.get_json() or {}).get('status')
    info, is_guest = _load_order_info(order_ref)
    if not info:
        return jsonify({'success': False, 'error': 'Order not found'}), 404

    current_idx = get_step_index(info['status'])
    if target_status and any(s['key'] == target_status for s in ORDER_STEPS):
        new_status = target_status
    elif current_idx < len(ORDER_STEPS) - 1:
        new_status = ORDER_STEPS[current_idx + 1]['key']
    else:
        new_status = 'delivered'

    if is_guest:
        orders = get_guest_orders()
        orders[str(order_ref)]['status'] = new_status
        save_guest_order(orders[str(order_ref)])
    else:
        order = Order.query.get(int(order_ref))
        order.status = new_status
        db.session.commit()

    return jsonify({
        'success': True,
        'status': new_status,
        'step_index': get_step_index(new_status),
    })

@app.route('/logout')
@login_required
def logout():
    logout_user()
    session.clear()
    return redirect(url_for('landing'))

# Ensure tables exist when imported by gunicorn / Cloud Run
with app.app_context():
    db.create_all()

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_DEBUG', 'false').lower() == 'true'
    print("🎉 MoodMeal AI is starting...")
    print("📸 Camera mood detection available:", FACE_DETECTION_AVAILABLE)
    print(f"🌐 Server running on: http://127.0.0.1:{port}")
    app.run(host='0.0.0.0', port=port, debug=debug)
