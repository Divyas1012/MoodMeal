# face_detector_simple.py
import cv2
import numpy as np
import random

class FaceDetector:
    def __init__(self):
        self.emotion_labels = ['happy', 'sad', 'angry', 'neutral', 'anxious', 'tired']
        
    def detect_emotion(self, image_file):
        try:
            # Read image
            image_data = image_file.read()
            img_array = np.frombuffer(image_data, np.uint8)
            img = cv2.imdecode(img_array, cv2.IMREAD_COLOR)
            
            if img is None:
                return self._get_random_emotion()
            
            # Simple face detection using OpenCV
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            # Load OpenCV's face detector
            face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
            
            # Detect faces
            faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
            
            if len(faces) > 0:
                # Face detected - use a simple heuristic based on face position/size
                # This is a simplified approach for demo purposes
                emotion = self._analyze_face_characteristics(faces[0], img)
                return emotion
            else:
                # No face detected, return random emotion
                return self._get_random_emotion()
                
        except Exception as e:
            print(f"Face detection error: {e}")
            return self._get_random_emotion()
    
    def _analyze_face_characteristics(self, face, img):
        """Simple heuristic-based emotion detection"""
        x, y, w, h = face
        
        # Simple heuristics (for demo purposes)
        # In a real application, you would use a proper emotion recognition model
        face_center_x = x + w/2
        face_center_y = y + h/2
        img_center_x = img.shape[1] / 2
        img_center_y = img.shape[0] / 2
        
        # Calculate distance from center
        distance_x = abs(face_center_x - img_center_x)
        distance_y = abs(face_center_y - img_center_y)
        
        # Simple rules based on face position and size
        if w > img.shape[1] * 0.4:  # Large face (close to camera)
            return random.choice(['happy', 'surprised'])
        elif distance_x > img.shape[1] * 0.2:  # Off-center face
            return random.choice(['sad', 'anxious'])
        elif h > w * 1.2:  # Tall face
            return random.choice(['neutral', 'tired'])
        else:
            return self._get_random_emotion()
    
    def _get_random_emotion(self):
        return random.choice(self.emotion_labels)
    
    def combine_emotions(self, face_emotion, voice_emotion):
        if face_emotion and voice_emotion:
            if face_emotion == voice_emotion:
                return face_emotion
            return face_emotion
        elif face_emotion:
            return face_emotion
        elif voice_emotion:
            return voice_emotion
        else:
            return 'neutral'