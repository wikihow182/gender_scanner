"""
Gender Detection Flask Application
Main application with AI model integration, web interface, and REST API endpoints
"""

import os
import base64
import io
import logging
from datetime import datetime
import numpy as np
import cv2
from PIL import Image
import tensorflow as tf
from flask import Flask, request, jsonify, render_template_string, send_from_directory
from werkzeug.utils import secure_filename
import json

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Global variables
model = None
face_cascade = None

def load_model():
    """Load the gender detection model"""
    global model
    try:
        model_path = os.path.join('model', 'model.h5')
        if not os.path.exists(model_path):
            logger.error(f"Model file not found at {model_path}")
            return False
        
        model = tf.keras.models.load_model(model_path)
        logger.info("Model loaded successfully")
        return True
    except Exception as e:
        logger.error(f"Error loading model: {str(e)}")
        return False

def load_face_cascade():
    """Load OpenCV Haar Cascade for face detection"""
    global face_cascade
    try:
        # Try different possible paths for haarcascade
        cascade_paths = [
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml',
            'haarcascade_frontalface_default.xml',
            os.path.join(cv2.__path__[0], 'data', 'haarcascade_frontalface_default.xml')
        ]
        
        for path in cascade_paths:
            if os.path.exists(path):
                face_cascade = cv2.CascadeClassifier(path)
                if not face_cascade.empty():
                    logger.info(f"Face cascade loaded from: {path}")
                    return True
        
        logger.error("Could not load face cascade classifier")
        return False
    except Exception as e:
        logger.error(f"Error loading face cascade: {str(e)}")
        return False

def preprocess_image(image_array):
    """Preprocess image for model prediction"""
    try:
        # Resize to model input size (64x64)
        image_resized = cv2.resize(image_array, (64, 64))
        
        # Normalize pixel values to [0, 1]
        image_normalized = image_resized.astype('float32') / 255.0
        
        # Add batch dimension
        image_batch = np.expand_dims(image_normalized, axis=0)
        
        return image_batch
    except Exception as e:
        logger.error(f"Error preprocessing image: {str(e)}")
        return None

def detect_faces(image_array):
    """Detect faces in image using OpenCV"""
    try:
        if face_cascade is None:
            return []
        
        # Convert to grayscale for face detection
        gray = cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY)
        
        # Detect faces
        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30)
        )
        
        return faces
    except Exception as e:
        logger.error(f"Error detecting faces: {str(e)}")
        return []

def predict_gender(face_image):
    """Predict gender for a face image"""
    try:
        if model is None:
            return None, 0.0
        
        # Preprocess the face image
        processed_image = preprocess_image(face_image)
        if processed_image is None:
            return None, 0.0
        
        # Make prediction
        prediction = model.predict(processed_image)
        confidence = float(prediction[0][0])
        
        # Interpret prediction (assuming 0 = female, 1 = male)
        if confidence > 0.5:
            gender = "male"
            confidence_score = confidence
        else:
            gender = "female"
            confidence_score = 1.0 - confidence
        
        return gender, confidence_score
    except Exception as e:
        logger.error(f"Error predicting gender: {str(e)}")
        return None, 0.0

def process_image_data(image_data):
    """Process base64 image data and return predictions"""
    try:
        # Decode base64 image
        try:
            # Remove data URL prefix if present
            if ',' in image_data:
                image_data = image_data.split(',')[1]
            
            image_bytes = base64.b64decode(image_data)
            image = Image.open(io.BytesIO(image_bytes))
            
            # Convert to RGB if necessary
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            # Convert to numpy array
            image_array = np.array(image)
            
        except Exception as e:
            logger.error(f"Error decoding image: {str(e)}")
            return {"error": "Format gambar tidak valid"}
        
        # Detect faces
        faces = detect_faces(image_array)
        
        if len(faces) == 0:
            return {"error": "Tidak terdeteksi wajah pada gambar"}
        
        # Process first face (can be extended for multiple faces)
        x, y, w, h = faces[0]
        face_image = image_array[y:y+h, x:x+w]
        
        # Predict gender
        gender, confidence = predict_gender(face_image)
        
        if gender is None:
            return {"error": "Gagal melakukan prediksi"}
        
        # Convert to Indonesian
        gender_id = "laki-laki" if gender == "male" else "perempuan"
        
        return {
            "prediksi": gender_id,
            "confidence": round(confidence, 2),
            "faces_detected": len(faces)
        }
        
    except Exception as e:
        logger.error(f"Error processing image: {str(e)}")
        return {"error": "Terjadi kesalahan saat memproses gambar"}

# HTML Templates
UPLOAD_TEMPLATE = """
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Gender Detection - Upload Image</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
        }
        
        .container {
            background: white;
            border-radius: 20px;
            box-shadow: 0 15px 35px rgba(0, 0, 0, 0.1);
            padding: 40px;
            max-width: 600px;
            width: 100%;
        }
        
        .header {
            text-align: center;
            margin-bottom: 30px;
        }
        
        .header h1 {
            color: #333;
            font-size: 2.5em;
            margin-bottom: 10px;
        }
        
        .header p {
            color: #666;
            font-size: 1.1em;
        }
        
        .upload-area {
            border: 3px dashed #667eea;
            border-radius: 15px;
            padding: 40px;
            text-align: center;
            transition: all 0.3s ease;
            margin-bottom: 20px;
            cursor: pointer;
        }
        
        .upload-area:hover {
            border-color: #764ba2;
            background: #f8f9ff;
        }
        
        .upload-area.dragover {
            border-color: #764ba2;
            background: #f0f4ff;
        }
        
        .upload-icon {
            font-size: 4em;
            color: #667eea;
            margin-bottom: 20px;
        }
        
        .upload-text {
            font-size: 1.2em;
            color: #666;
            margin-bottom: 15px;
        }
        
        .file-input {
            display: none;
        }
        
        .btn {
            background: #667eea;
            color: white;
            border: none;
            padding: 12px 30px;
            border-radius: 25px;
            font-size: 1em;
            cursor: pointer;
            transition: all 0.3s ease;
        }
        
        .btn:hover {
            background: #764ba2;
            transform: translateY(-2px);
        }
        
        .btn:disabled {
            background: #ccc;
            cursor: not-allowed;
            transform: none;
        }
        
        .preview-area {
            margin-top: 20px;
            text-align: center;
            display: none;
        }
        
        .preview-image {
            max-width: 100%;
            max-height: 300px;
            border-radius: 10px;
            margin-bottom: 20px;
        }
        
        .result-area {
            margin-top: 20px;
            padding: 20px;
            border-radius: 10px;
            display: none;
        }
        
        .result-success {
            background: #d4edda;
            border: 1px solid #c3e6cb;
            color: #155724;
        }
        
        .result-error {
            background: #f8d7da;
            border: 1px solid #f5c6cb;
            color: #721c24;
        }
        
        .loading {
            display: none;
            text-align: center;
            padding: 20px;
        }
        
        .spinner {
            border: 4px solid #f3f3f3;
            border-top: 4px solid #667eea;
            border-radius: 50%;
            width: 40px;
            height: 40px;
            animation: spin 1s linear infinite;
            margin: 0 auto 10px;
        }
        
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        
        @media (max-width: 768px) {
            .container {
                padding: 20px;
            }
            
            .header h1 {
                font-size: 2em;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Gender Detection</h1>
            <p>Upload gambar untuk deteksi gender menggunakan AI</p>
        </div>
        
        <div class="upload-area" id="uploadArea">
            <div class="upload-icon">📷</div>
            <div class="upload-text">Drag & drop gambar di sini atau klik untuk memilih file</div>
            <button type="button" class="btn" onclick="document.getElementById('fileInput').click()">
                Pilih Gambar
            </button>
            <input type="file" id="fileInput" class="file-input" accept="image/*">
        </div>
        
        <div class="preview-area" id="previewArea">
            <img id="previewImage" class="preview-image" alt="Preview">
            <br>
            <button type="button" class="btn" id="analyzeBtn">Analisis Gambar</button>
        </div>
        
        <div class="loading" id="loading">
            <div class="spinner"></div>
            <p>Sedang menganalisis gambar...</p>
        </div>
        
        <div class="result-area" id="resultArea"></div>
    </div>

    <script>
        const uploadArea = document.getElementById('uploadArea');
        const fileInput = document.getElementById('fileInput');
        const previewArea = document.getElementById('previewArea');
        const previewImage = document.getElementById('previewImage');
        const analyzeBtn = document.getElementById('analyzeBtn');
        const loading = document.getElementById('loading');
        const resultArea = document.getElementById('resultArea');
        
        // Drag and drop functionality
        uploadArea.addEventListener('dragover', (e) => {
            e.preventDefault();
            uploadArea.classList.add('dragover');
        });
        
        uploadArea.addEventListener('dragleave', () => {
            uploadArea.classList.remove('dragover');
        });
        
        uploadArea.addEventListener('drop', (e) => {
            e.preventDefault();
            uploadArea.classList.remove('dragover');
            const files = e.dataTransfer.files;
            if (files.length > 0) {
                handleFile(files[0]);
            }
        });
        
        uploadArea.addEventListener('click', () => {
            fileInput.click();
        });
        
        fileInput.addEventListener('change', (e) => {
            if (e.target.files.length > 0) {
                handleFile(e.target.files[0]);
            }
        });
        
        function handleFile(file) {
            if (!file.type.startsWith('image/')) {
                showResult('Format file tidak didukung. Harap pilih file gambar.', 'error');
                return;
            }
            
            if (file.size > 16 * 1024 * 1024) {
                showResult('Ukuran file terlalu besar. Maksimal 16MB.', 'error');
                return;
            }
            
            const reader = new FileReader();
            reader.onload = (e) => {
                previewImage.src = e.target.result;
                previewArea.style.display = 'block';
                resultArea.style.display = 'none';
            };
            reader.readAsDataURL(file);
        }
        
        analyzeBtn.addEventListener('click', () => {
            const imageSrc = previewImage.src;
            if (!imageSrc) return;
            
            // Extract base64 data
            const base64Data = imageSrc.split(',')[1];
            
            // Show loading
            loading.style.display = 'block';
            analyzeBtn.disabled = true;
            resultArea.style.display = 'none';
            
            // Send to API
            fetch('/api/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    image_data: base64Data
                })
            })
            .then(response => response.json())
            .then(data => {
                loading.style.display = 'none';
                analyzeBtn.disabled = false;
                
                if (data.error) {
                    showResult(data.error, 'error');
                } else {
                    const confidence = Math.round(data.confidence * 100);
                    const message = `
                        <h3>Hasil Prediksi</h3>
                        <p><strong>Gender:</strong> ${data.prediksi}</p>
                        <p><strong>Confidence:</strong> ${confidence}%</p>
                        <p><strong>Wajah terdeteksi:</strong> ${data.faces_detected || 1}</p>
                    `;
                    showResult(message, 'success');
                }
            })
            .catch(error => {
                loading.style.display = 'none';
                analyzeBtn.disabled = false;
                showResult('Terjadi kesalahan saat menganalisis gambar.', 'error');
                console.error('Error:', error);
            });
        });
        
        function showResult(message, type) {
            resultArea.innerHTML = message;
            resultArea.className = `result-area result-${type}`;
            resultArea.style.display = 'block';
        }
    </script>
</body>
</html>
"""



# Routes
@app.route('/')
def index():
    """Homepage with upload interface"""
    return render_template_string(UPLOAD_TEMPLATE)

@app.route('/health')
def health_check():
    """Health check endpoint"""
    model_status = "loaded" if model is not None else "not_loaded"
    cascade_status = "loaded" if face_cascade is not None else "not_loaded"
    
    return jsonify({
        "status": "healthy",
        "model_status": model_status,
        "face_cascade_status": cascade_status,
        "timestamp": datetime.now().isoformat()
    })

@app.route('/api/predict', methods=['POST'])
def api_predict():
    """Main API endpoint for gender prediction"""
    try:
        # Validate request
        if not request.is_json:
            return jsonify({"error": "Content-Type harus application/json"}), 400
        
        data = request.get_json()
        if not data or 'image_data' not in data:
            return jsonify({"error": "Field 'image_data' diperlukan"}), 400
        
        image_data = data['image_data']
        if not image_data:
            return jsonify({"error": "Data gambar tidak boleh kosong"}), 400
        
        # Process image
        result = process_image_data(image_data)
        
        if "error" in result:
            return jsonify(result), 400
        
        return jsonify(result)
        
    except Exception as e:
        logger.error(f"Error in API predict: {str(e)}")
        return jsonify({"error": "Terjadi kesalahan server internal"}), 500

@app.route('/upload', methods=['POST'])
def upload_file():
    """Upload endpoint for web interface"""
    try:
        if 'file' not in request.files:
            return jsonify({"error": "Tidak ada file yang diunggah"}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({"error": "Tidak ada file yang dipilih"}), 400
        
        if file:
            # Read file data
            file_data = file.read()
            
            # Convert to base64
            image_data = base64.b64encode(file_data).decode('utf-8')
            
            # Process image
            result = process_image_data(image_data)
            
            if "error" in result:
                return jsonify(result), 400
            
            return jsonify(result)
    
    except Exception as e:
        logger.error(f"Error in upload: {str(e)}")
        return jsonify({"error": "Terjadi kesalahan saat mengunggah file"}), 500

@app.errorhandler(413)
def too_large(e):
    return jsonify({"error": "File terlalu besar. Maksimal 16MB"}), 413

@app.errorhandler(400)
def bad_request(e):
    return jsonify({"error": "Request tidak valid"}), 400

@app.errorhandler(500)
def internal_error(e):
    return jsonify({"error": "Terjadi kesalahan server internal"}), 500

# Initialize the application
def initialize_app():
    """Initialize model and face cascade"""
    logger.info("Initializing Gender Detection Application...")
    
    # Load model
    if not load_model():
        logger.error("Failed to load model. Application may not work properly.")
    
    # Load face cascade
    if not load_face_cascade():
        logger.error("Failed to load face cascade. Face detection may not work.")
    
    logger.info("Application initialized successfully!")

if __name__ == '__main__':
    initialize_app()
    app.run(debug=True, host='0.0.0.0', port=5000)