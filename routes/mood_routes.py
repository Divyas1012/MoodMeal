from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from datetime import datetime

from extensions import db  # Import from extensions

mood_bp = Blueprint('mood_bp', __name__)

# Your routes here

from models.mood import Mood
from utils.face_detector import FaceDetector
from utils.voice_detector import VoiceDetector

mood_bp = Blueprint('mood', __name__)
face_detector = FaceDetector()
voice_detector = VoiceDetector()

@mood_bp.route('/detect_mood', methods=['POST'])
@login_required
def detect_mood():
    try:
        # Face emotion detection
        face_data = request.files.get('face_image')
        face_emotion = face_detector.detect_emotion(face_data) if face_data else None
        
        # Voice emotion detection
        voice_data = request.files.get('voice_audio')
        voice_emotion = voice_detector.detect_emotion(voice_data) if voice_data else None
        
        # Combine emotions
        final_mood = face_detector.combine_emotions(face_emotion, voice_emotion)
        
        # Save mood to database
        mood_record = Mood(
            user_id=current_user.id,
            face_emotion=face_emotion,
            voice_emotion=voice_emotion,
            final_mood=final_mood,
            timestamp=datetime.utcnow()
        )
        db.session.add(mood_record)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'mood': final_mood,
            'message': f'You seem {final_mood}'
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})