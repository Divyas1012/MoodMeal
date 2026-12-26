import speech_recognition as sr
import librosa
import numpy as np
import io

class VoiceDetector:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.emotion_map = {
            'angry': 'angry',
            'happy': 'happy',
            'sad': 'sad',
            'neutral': 'neutral',
            'fear': 'anxious'
        }
    
    def detect_emotion(self, audio_file):
        try:
            # For demo purposes, return a simulated emotion
            # In production, you would use the actual audio analysis code
            emotions = ['happy', 'sad', 'angry', 'neutral', 'anxious']
            import random
            return random.choice(emotions)
            
            # Actual implementation would go here
            # audio_data, sr = librosa.load(io.BytesIO(audio_file.read()), sr=22050)
            # features = self.extract_audio_features(audio_data, sr)
            # emotion = self.analyze_features(features)
            # return emotion
            
        except Exception as e:
            print(f"Voice detection error: {e}")
            return 'neutral'
    
    def extract_audio_features(self, audio_data, sample_rate):
        features = {}
        features['energy'] = np.mean(audio_data ** 2)
        features['zcr'] = np.mean(librosa.feature.zero_crossing_rate(audio_data))
        spectral_centroids = librosa.feature.spectral_centroid(y=audio_data, sr=sample_rate)
        features['spectral_centroid'] = np.mean(spectral_centroids)
        return features
    
    def analyze_features(self, features):
        energy = features['energy']
        zcr = features['zcr']
        
        if energy > 0.1 and zcr > 0.1:
            return 'angry'
        elif energy > 0.05 and zcr > 0.05:
            return 'happy'
        elif energy < 0.02 and zcr < 0.05:
            return 'sad'
        else:
            return 'neutral'