class MoodDetection {
    constructor() {
        this.videoElement = document.getElementById('videoElement');
        this.canvasElement = document.getElementById('canvasElement');
        this.captureButton = document.getElementById('captureFace');
        this.recordButton = document.getElementById('recordVoice');
        this.stopButton = document.getElementById('stopRecord');
        this.moodResult = document.getElementById('moodResult');
        this.moodDisplay = document.getElementById('moodDisplay');
        this.recommendationsSection = document.getElementById('recommendationsSection');
        this.recommendationsGrid = document.getElementById('recommendationsGrid');
        
        this.mediaRecorder = null;
        this.audioChunks = [];
        this.faceImage = null;
        this.voiceAudio = null;
        
        this.init();
    }
    
    init() {
        this.initCamera();
        this.initVoiceRecording();
        this.setupEventListeners();
    }
    
    initCamera() {
        if (navigator.mediaDevices && navigator.mediaDevices.getUserMedia) {
            navigator.mediaDevices.getUserMedia({ video: true })
                .then(stream => {
                    this.videoElement.srcObject = stream;
                })
                .catch(error => {
                    console.error('Camera error:', error);
                    this.showError('Unable to access camera. Please check permissions.');
                });
        }
    }
    
    initVoiceRecording() {
        this.recordButton.addEventListener('click', () => this.startRecording());
        this.stopButton.addEventListener('click', () => this.stopRecording());
    }
    
    setupEventListeners() {
        this.captureButton.addEventListener('click', () => this.captureFace());
    }
    
    captureFace() {
        const context = this.canvasElement.getContext('2d');
        this.canvasElement.width = this.videoElement.videoWidth;
        this.canvasElement.height = this.videoElement.videoHeight;
        context.drawImage(this.videoElement, 0, 0);
        
        this.canvasElement.toBlob(blob => {
            this.faceImage = blob;
            this.processMoodDetection();
        }, 'image/jpeg');
    }
    
    async startRecording() {
        try {
            const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
            this.mediaRecorder = new MediaRecorder(stream);
            this.audioChunks = [];
            
            this.mediaRecorder.ondataavailable = event => {
                this.audioChunks.push(event.data);
            };
            
            this.mediaRecorder.onstop = () => {
                this.voiceAudio = new Blob(this.audioChunks, { type: 'audio/wav' });
                this.processMoodDetection();
            };
            
            this.mediaRecorder.start();
            this.recordButton.classList.add('hidden');
            this.stopButton.classList.remove('hidden');
            
        } catch (error) {
            console.error('Recording error:', error);
            this.showError('Unable to access microphone. Please check permissions.');
        }
    }
    
    stopRecording() {
        if (this.mediaRecorder && this.mediaRecorder.state !== 'inactive') {
            this.mediaRecorder.stop();
            this.mediaRecorder.stream.getTracks().forEach(track => track.stop());
            this.recordButton.classList.remove('hidden');
            this.stopButton.classList.add('hidden');
        }
    }
    
    async processMoodDetection() {
        if (!this.faceImage && !this.voiceAudio) return;
        
        const formData = new FormData();
        if (this.faceImage) formData.append('face_image', this.faceImage, 'face.jpg');
        if (this.voiceAudio) formData.append('voice_audio', this.voiceAudio, 'voice.wav');
        
        try {
            const response = await fetch('/detect_mood', {
                method: 'POST',
                body: formData
            });
            
            const result = await response.json();
            
            if (result.success) {
                this.displayMood(result.mood, result.message);
                this.getRecommendations(result.mood);
            } else {
                this.showError(result.error);
            }
            
        } catch (error) {
            console.error('Mood detection error:', error);
            this.showError('Failed to detect mood. Please try again.');
        }
    }
    
    displayMood(mood, message) {
        const moodEmojis = {
            'happy': '😊',
            'sad': '😢',
            'angry': '😠',
            'anxious': '😰',
            'neutral': '😐',
            'surprised': '😲',
            'disgusted': '🤢'
        };
        
        this.moodDisplay.innerHTML = `
            <div class="text-center">
                <div class="text-6xl mb-4">${moodEmojis[mood] || '😊'}</div>
                <h3 class="text-2xl font-semibold text-gold mb-2">${message}</h3>
                <p class="text-light-gold">Mood detected: <span class="font-semibold">${mood}</span></p>
            </div>
        `;
        
        this.moodResult.classList.remove('hidden');
    }
    
    async getRecommendations(mood) {
        try {
            const response = await fetch('/get_recommendations', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ mood: mood })
            });
            
            const result = await response.json();
            
            if (result.success) {
                this.displayRecommendations(result.recommendations);
            } else {
                this.showError('Failed to get recommendations.');
            }
            
        } catch (error) {
            console.error('Recommendations error:', error);
            this.showError('Failed to load recommendations.');
        }
    }
    
    displayRecommendations(recommendations) {
        this.recommendationsGrid.innerHTML = '';
        
        recommendations.forEach(food => {
            const foodCard = `
                <div class="bg-rich-black rounded-lg border border-gold overflow-hidden">
                    <img src="${food.image}" alt="${food.name}" class="w-full h-48 object-cover">
                    <div class="p-4">
                        <h3 class="text-xl font-semibold text-gold mb-2">${food.name}</h3>
                        <p class="text-gray-300 text-sm mb-3">${food.description}</p>
                        
                        <div class="mb-3">
                            <h4 class="text-gold font-semibold mb-1">Health Benefits:</h4>
                            <p class="text-gray-300 text-sm">${food.health_benefits}</p>
                        </div>
                        
                        <div class="mb-4">
                            <h4 class="text-gold font-semibold mb-1">Mood Impact:</h4>
                            <p class="text-gray-300 text-sm">${food.mood_impact}</p>
                        </div>
                        
                        <div class="flex space-x-2">
                            <a href="/food/${food.id}" class="flex-1 bg-gold text-rich-black text-center py-2 rounded-lg font-semibold hover:bg-dark-gold transition">
                                View Details
                            </a>
                            <button onclick="orderFood(${food.id}, '${food.name}')" class="flex-1 border border-gold text-gold text-center py-2 rounded-lg font-semibold hover:bg-gold hover:text-rich-black transition">
                                Order Now
                            </button>
                        </div>
                    </div>
                </div>
            `;
            
            this.recommendationsGrid.innerHTML += foodCard;
        });
        
        this.recommendationsSection.classList.remove('hidden');
    }
    
    showError(message) {
        alert('Error: ' + message);
    }
}

// Global function for ordering
async function orderFood(foodId, foodName) {
    try {
        const response = await fetch('/order', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                food_id: foodId,
                food_name: foodName,
                restaurant_name: 'Premium Restaurant'
            })
        });
        
        const result = await response.json();
        
        if (result.success) {
            if (navigator.geolocation) {
                navigator.geolocation.getCurrentPosition(position => {
                    const { latitude, longitude } = position.coords;
                    window.location.href = `/restaurants?food=${encodeURIComponent(foodName)}&lat=${latitude}&lng=${longitude}`;
                }, () => {
                    window.location.href = `/restaurants?food=${encodeURIComponent(foodName)}`;
                });
            } else {
                window.location.href = `/restaurants?food=${encodeURIComponent(foodName)}`;
            }
        } else {
            alert('Failed to create order: ' + result.error);
        }
        
    } catch (error) {
        console.error('Order error:', error);
        alert('Failed to place order.');
    }
}

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new MoodDetection();
});