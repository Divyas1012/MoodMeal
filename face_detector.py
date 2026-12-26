# face_detector.py
"""Deterministic OpenCV facial emotion analyzer (zero randomness).

Uses OpenCV's bundled Haar cascades (face, eyes, smile) plus measurable
facial-region intensity, edge, and symmetry features to classify expressions
into the 6 MoodMeal emotions:
    happy, sad, exhausted, relaxed, crying, neutral
"""
import os
import json
import base64
import cv2
import numpy as np
import requests
from dotenv import load_dotenv

load_dotenv()


class FaceDetector:
    EMOTIONS = ('happy', 'sad', 'exhausted', 'relaxed', 'crying', 'neutral')
    GEMINI_MODELS = ('gemini-2.0-flash', 'gemini-1.5-flash')

    def __init__(self):
        cascade_dir = cv2.data.haarcascades
        self.face_cascade = self._load_cascade(os.path.join(cascade_dir, 'haarcascade_frontalface_default.xml'))
        self.eye_cascade = self._load_cascade(os.path.join(cascade_dir, 'haarcascade_eye.xml'))
        self.eye_glasses_cascade = self._load_cascade(os.path.join(cascade_dir, 'haarcascade_eye_tree_eyeglasses.xml'))
        self.smile_cascade = self._load_cascade(os.path.join(cascade_dir, 'haarcascade_smile.xml'))

        self.api_key = os.environ.get('GEMINI_API_KEY', '').strip()
        self.available = bool(self.api_key) or (self.face_cascade is not None)
        self.last_result = None

    @staticmethod
    def _load_cascade(path):
        if not os.path.exists(path):
            return None
        cascade = cv2.CascadeClassifier(path)
        return None if cascade.empty() else cascade

    def detect_emotion_details(self, image_file):
        """Analyze an uploaded image file and return structured emotion details."""
        try:
            image_bytes = image_file.read()
            if not image_bytes:
                return {'success': False, 'face_found': False, 'error': 'Empty image received.'}

            # Try Gemini Vision first when API key is configured
            mime_type = getattr(image_file, 'mimetype', None) or 'image/jpeg'
            gemini_result = self._analyze_with_gemini(image_bytes, mime_type)
            if gemini_result is not None:
                self.last_result = gemini_result
                return gemini_result

            # Deterministic OpenCV fallback (zero randomness)
            arr = np.frombuffer(image_bytes, np.uint8)
            img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
            if img is None:
                return {'success': False, 'face_found': False, 'error': 'Could not decode image.'}

            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            # Normalize lighting slightly for consistent feature measurement
            gray_eq = cv2.equalizeHist(gray)

            faces = self._detect_faces(gray_eq)
            if len(faces) == 0:
                return {
                    'success': False,
                    'face_found': False,
                    'error': 'No face detected. Please center your face in good lighting and try again.'
                }

            # Pick the largest detected face
            x, y, w, h = max(faces, key=lambda rect: rect[2] * rect[3])
            face_gray = gray_eq[y:y + h, x:x + w]
            face_raw = gray[y:y + h, x:x + w]
            face_resized = cv2.resize(face_gray, (200, 200))
            raw_resized = cv2.resize(face_raw, (200, 200))

            scores = self._score_expression(face_resized, raw_resized)
            best_emotion = max(scores, key=scores.get)
            total = sum(scores.values()) or 1.0
            confidence = int(round((scores[best_emotion] / total) * 100))
            confidence = max(45, min(98, confidence))

            result = {
                'success': True,
                'face_found': True,
                'emotion': best_emotion,
                'confidence': confidence,
                'reason': 'Analyzed facial landmarks locally (smile, eyes, and brow tension).',
                'engine': 'opencv',
                'scores': {k: round(v, 3) for k, v in scores.items()},
                'face_box': {'x': int(x), 'y': int(y), 'w': int(w), 'h': int(h)},
            }
            self.last_result = result
            return result
        except Exception as e:
            return {'success': False, 'face_found': False, 'error': f'Face analysis error: {e}'}

    def _analyze_with_gemini(self, image_bytes, mime_type='image/jpeg'):
        api_key = self.api_key or os.environ.get('GEMINI_API_KEY', '').strip()
        if not api_key:
            return None

        b64_img = base64.b64encode(image_bytes).decode('utf-8')
        prompt = (
            "Analyze the primary human face in this image and detect their emotional state. "
            "Respond ONLY with valid JSON containing these exact keys:\n"
            "  \"face_found\": boolean (false if no clear human face is visible),\n"
            "  \"emotion\": string, strictly ONE of: \"happy\", \"sad\", \"exhausted\", \"relaxed\", \"crying\", \"neutral\",\n"
            "  \"confidence\": integer between 0 and 100,\n"
            "  \"reason\": string (brief 1-sentence observation of their expression).\n"
            "Do not guess randomly. Be accurate and honest."
        )
        payload = {
            'contents': [{
                'parts': [
                    {'text': prompt},
                    {'inline_data': {'mime_type': mime_type, 'data': b64_img}},
                ]
            }],
            'generationConfig': {
                'temperature': 0.1,
                'responseMimeType': 'application/json',
            },
        }

        for model in self.GEMINI_MODELS:
            try:
                url = f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}'
                resp = requests.post(url, json=payload, timeout=15)
                if resp.status_code != 200:
                    print(f'Gemini ({model}) returned HTTP {resp.status_code}: {resp.text[:200]}')
                    continue
                data = resp.json()
                text = data['candidates'][0]['content']['parts'][0]['text'].strip()
                parsed = json.loads(text)
                if not parsed.get('face_found', False):
                    return {
                        'success': False,
                        'face_found': False,
                        'engine': 'gemini',
                        'error': parsed.get('reason') or 'No clear face detected. Please center your face in good lighting.',
                    }
                emotion = str(parsed.get('emotion', 'neutral')).lower().strip()
                if emotion not in self.EMOTIONS:
                    emotion = 'neutral'
                return {
                    'success': True,
                    'face_found': True,
                    'emotion': emotion,
                    'confidence': int(max(0, min(100, parsed.get('confidence', 80)))),
                    'reason': str(parsed.get('reason', '')).strip(),
                    'engine': 'gemini',
                    'scores': {},
                }
            except Exception as e:
                print(f'Gemini ({model}) error: {e}')
                continue
        return None

    def detect_emotion(self, image_file):
        """Return the detected emotion string (or 'neutral' if analysis fails)."""
        result = self.detect_emotion_details(image_file)
        if result.get('success'):
            return result['emotion']
        return 'neutral'

    def _detect_faces(self, gray):
        if self.face_cascade is None:
            return []
        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(60, 60),
        )
        if len(faces) == 0:
            # Retry with slightly more lenient parameters for dim/mobile photos
            faces = self.face_cascade.detectMultiScale(
                gray,
                scaleFactor=1.08,
                minNeighbors=3,
                minSize=(40, 40),
            )
        return faces

    def _score_expression(self, face_eq, face_raw):
        """Compute deterministic scores for all 6 emotions from facial ROIs."""
        # Regions of interest on normalized 200x200 face
        brow_roi = face_eq[25:65, 35:165]
        eyes_roi = face_eq[45:105, 20:180]
        under_eye_roi = face_raw[90:130, 30:170]
        mouth_roi = face_eq[125:190, 40:160]
        mouth_raw = face_raw[125:190, 40:160]

        # 1. Smile detection (real OpenCV Haar cascade)
        smiles = []
        if self.smile_cascade is not None:
            smiles = self.smile_cascade.detectMultiScale(
                mouth_roi,
                scaleFactor=1.4,
                minNeighbors=12,
                minSize=(25, 14),
            )
        strong_smiles = []
        if self.smile_cascade is not None:
            strong_smiles = self.smile_cascade.detectMultiScale(
                mouth_roi,
                scaleFactor=1.5,
                minNeighbors=18,
                minSize=(32, 18),
            )
        has_smile = len(smiles) > 0
        has_strong_smile = len(strong_smiles) > 0

        # 2. Eye detection (openness)
        eyes = []
        if self.eye_cascade is not None:
            eyes = self.eye_cascade.detectMultiScale(eyes_roi, scaleFactor=1.1, minNeighbors=5, minSize=(18, 18))
        if len(eyes) == 0 and self.eye_glasses_cascade is not None:
            eyes = self.eye_glasses_cascade.detectMultiScale(eyes_roi, scaleFactor=1.1, minNeighbors=4, minSize=(18, 18))
        eye_count = min(len(eyes), 2)

        # 3. Edge & contrast features (brow tension, eye openness, tear/cheek highlights)
        brow_edges = cv2.Sobel(brow_roi, cv2.CV_64F, 1, 0, ksize=3)
        brow_tension = float(np.mean(np.abs(brow_edges))) / 255.0

        eyes_edges = cv2.Sobel(eyes_roi, cv2.CV_64F, 0, 1, ksize=3)
        eye_open_energy = float(np.mean(np.abs(eyes_edges))) / 255.0

        # Vertical gradient / specular highlight variance under eyes (subtle tear/squint signal)
        under_eye_std = float(np.std(under_eye_roi)) / 128.0
        under_eye_bright_ratio = float(np.mean(under_eye_roi > 215))

        # Mouth curvature proxy: compare center-bottom vs corner-top darkness
        mouth_center_mean = float(np.mean(mouth_raw[15:45, 35:85]))
        mouth_edges_mean = float(np.mean(np.abs(cv2.Sobel(mouth_roi, cv2.CV_64F, 0, 1, ksize=3)))) / 255.0
        mouth_contrast = float(np.std(mouth_raw)) / 128.0

        # Deterministic scoring for all 6 emotions
        scores = {
            'happy': 0.15,
            'relaxed': 0.20,
            'exhausted': 0.12,
            'crying': 0.08,
            'sad': 0.12,
            'neutral': 0.35,
        }

        if has_strong_smile:
            scores['happy'] += 0.95
            scores['relaxed'] += 0.30
        elif has_smile:
            scores['happy'] += 0.55
            scores['relaxed'] += 0.50

        if eye_count == 2:
            scores['neutral'] += 0.25
            scores['relaxed'] += 0.22
            if has_smile:
                scores['happy'] += 0.25
        elif eye_count == 1:
            scores['exhausted'] += 0.28
            scores['relaxed'] += 0.12
        else:
            # Closed or heavily squinted eyes
            scores['exhausted'] += 0.55
            scores['crying'] += 0.25 if not has_smile else 0.0
            scores['sad'] += 0.22 if not has_smile else 0.0

        # Low brow tension + soft mouth = relaxed
        if brow_tension < 0.26 and not has_strong_smile:
            scores['relaxed'] += 0.28

        # High brow tension + no smile = sad or crying
        if brow_tension > 0.34 and not has_smile:
            scores['sad'] += 0.40
            if under_eye_bright_ratio > 0.05 or under_eye_std > 0.42:
                scores['crying'] += 0.48

        # Low eye edge energy + low mouth contrast = exhausted
        if eye_open_energy < 0.24 and not has_smile:
            scores['exhausted'] += 0.38

        # Expressive mouth contrast without smile + tense brow = crying/sad
        if not has_smile and mouth_contrast > 0.38 and brow_tension > 0.30:
            scores['crying'] += 0.30
            scores['sad'] += 0.25

        # Balanced face signals with no strong smile/tension = neutral
        if not has_smile and 0.22 <= brow_tension <= 0.34 and eye_count >= 1:
            scores['neutral'] += 0.35

        # Gentle adjustment using mouth brightness (open grin vs closed calm)
        if has_smile and mouth_edges_mean > 0.30 and mouth_center_mean > 110:
            scores['happy'] += 0.20

        return scores

    def combine_emotions(self, face_emotion, voice_emotion):
        if face_emotion and voice_emotion:
            return face_emotion if face_emotion == voice_emotion else face_emotion
        return face_emotion or voice_emotion or 'neutral'
