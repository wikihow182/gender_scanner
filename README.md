# Gender Detection Flask Application

AI-powered gender detection menggunakan Flask, TensorFlow, dan OpenCV dengan interface web yang modern dan REST API yang lengkap.

## 📋 Daftar Isi

- [Features](#-features)
- [Teknologi](#-teknologi)
- [Quick Start](#-quick-start)
- [Installation Guide](#-installation-guide)
- [API Documentation](#-api-documentation)
- [Web Interface](#-web-interface)
- [Testing](#-testing)
- [Development](#-development)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)

## ✨ Features

### 🧠 AI Model Integration

- ✅ Load TensorFlow/Keras model (.h5 format)
- ✅ Gender prediction dengan confidence score
- ✅ Face detection menggunakan OpenCV Haar Cascades
- ✅ Image preprocessing (resize ke 64x64, normalisasi)
- ✅ Handle multiple faces dalam satu gambar
- ✅ Return prediction: "male"/"female" dengan confidence 0-1

### 🌐 Web Interface

- ✅ Homepage untuk upload gambar (drag & drop + file picker)
- ✅ Image preview sebelum analyze
- ✅ Loading spinner saat processing
- ✅ Display hasil dengan confidence percentage
- ✅ Responsive design untuk mobile

### 📡 REST API Endpoints

- ✅ `POST /api/predict` - Main API dengan JSON base64
- ✅ `POST /upload` - Multipart form untuk web interface
- ✅ `GET /health` - Health check endpoint
- ✅ `GET /` - Homepage

### 🧪 Testing & Documentation

- ✅ Comprehensive testing suite
- ✅ Image to base64 converter
- ✅ Automated API testing
- ✅ Postman collection
- ✅ cURL examples
- ✅ Frontend testing tools

### ⚙️ Setup & Environment

- ✅ Virtual environment setup scripts (Windows)
- ✅ PowerShell scripts untuk venv management
- ✅ Requirements.txt dengan version compatibility
- ✅ One-click setup script
- ✅ Interactive venv manager

## 🛠 Teknologi

- **Backend**: Flask 3.x, Python 3.8+
- **AI/ML**: TensorFlow 2.16+, OpenCV, NumPy
- **Image Processing**: Pillow (PIL)
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Development**: PowerShell scripts, Batch files
- **Testing**: Requests, Postman

## 🚀 Quick Start

### Option 1: One-Click Setup (Recommended)

```bash
# Double-click atau run dari terminal
quick_setup.bat
```

### Option 2: Manual Setup

```bash
# 1. Clone/download project
# 2. Pastikan Python 3.8+ terinstall
python --version

# 3. Run setup script
setup.bat

# 4. Aktifkan virtual environment
venv\Scripts\activate

# 5. Run aplikasi
python app.py
```

### Option 3: PowerShell

```powershell
# Set execution policy jika diperlukan
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Run PowerShell setup
.\venv_setup.ps1
```

## 📦 Installation Guide

### Requirements

- **Python 3.8+** (Tested on Python 3.8-3.12)
- **Windows 10/11** (Scripts optimized for Windows)
- **4GB+ RAM** (Untuk TensorFlow)
- **Model file**: `model/model.h5` (harus ada)

### Step-by-step Installation

#### 1. Persiapan Environment

```bash
# Check Python installation
python --version
pip --version

# Pastikan pip up-to-date
python -m pip install --upgrade pip
```

#### 2. Setup Virtual Environment

```bash
# Automated setup
setup.bat

# Atau manual
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

#### 3. Model Setup

```
Pastikan file model.h5 ada di:
📁 Backend/
  📁 model/
    📄 model.h5  ← File ini harus ada!
```

#### 4. Verifikasi Installation

```bash
# Test dependencies
python -c "import tensorflow, cv2, flask; print('All dependencies OK!')"

# Run health check
python app.py
# Buka: http://localhost:5000/health
```

### Alternative Installation Methods

#### Flexible Requirements (Jika Ada Konflik Version)

File requirements.txt sudah menggunakan versi yang fleksibel.

#### Manual Installation

```bash
pip install flask>=3.0.0
pip install tensorflow>=2.15.0
pip install opencv-python>=4.8.0
pip install pillow>=10.0.0
pip install numpy>=1.24.0
```

## 📡 API Documentation

### Base URL

```
http://localhost:5000
```

### Authentication

Tidak memerlukan authentication.

### Content-Type

- Request: `application/json`
- Response: `application/json`

### Main Endpoints

#### 1. Health Check

```http
GET /health
```

**Response:**

```json
{
  "status": "healthy",
  "model_status": "loaded",
  "face_cascade_status": "loaded",
  "timestamp": "2024-03-15T10:30:00.123456"
}
```

#### 2. Main API Predict

```http
POST /api/predict
Content-Type: application/json

{
    "image_data": "base64_encoded_image_string"
}
```

**Success Response:**

```json
{
  "prediksi": "laki-laki",
  "confidence": 0.95,
  "faces_detected": 1
}
```

**Error Response:**

```json
{
  "error": "Tidak terdeteksi wajah pada gambar"
}
```

#### 3. File Upload (Multipart)

```http
POST /upload
Content-Type: multipart/form-data

Form field: file (image file)
```

### cURL Examples

#### Basic Prediction

```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "image_data": "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8/5+hHgAHggJ/PchI7wAAAABJRU5ErkJggg=="
  }'
```

#### Health Check

```bash
curl -X GET http://localhost:5000/health
```

#### File Upload

```bash
curl -X POST http://localhost:5000/upload \
  -F "file=@path/to/image.jpg"
```

### Error Codes

| Code | Description           | Example                            |
| ---- | --------------------- | ---------------------------------- |
| 200  | Success               | Prediction successful              |
| 400  | Bad Request           | Invalid image data, missing fields |
| 413  | Payload Too Large     | File > 16MB                        |
| 500  | Internal Server Error | Model loading error                |

## 🌐 Web Interface

### Homepage (Upload Interface)

- **URL**: `http://localhost:5000/`
- **Features**:
  - Drag & drop upload area
  - File picker dengan validation
  - Image preview
  - Real-time prediction results
  - Error handling dengan user-friendly messages

### Frontend Testing (Standalone)

- **Files**: `frontend-testing/index.html`
- **Purpose**: Test API tanpa menjalankan Flask server
- **Features**: Configurable API URL, comprehensive error handling

## 🧪 Testing

### Automated Testing Suite

#### 1. Demo API Testing

```bash
python demo_api_testing.py
```

**Features:**

- ✅ Health check test
- ✅ Valid image prediction test
- ✅ Invalid input handling test
- ✅ Performance measurement
- ✅ Comprehensive test reporting

#### 2. Individual API Test

```bash
python test_api_predict.py
```

**Features:**

- ✅ Simple prediction test
- ✅ Load from file or generate test image
- ✅ Interactive testing

#### 3. Image Converter Utility

```bash
python image_to_base64.py
```

**Features:**

- ✅ Convert image files to base64
- ✅ Generate test images
- ✅ Batch conversion
- ✅ Create JSON test files

### Postman Testing

#### Import Collection

1. Open Postman
2. Import `Gender_Detection_API.postman_collection.json`
3. Set environment variable `base_url` to `http://localhost:5000`
4. Run collection or individual requests

#### Available Tests

- ✅ Health Check
- ✅ Valid prediction request
- ✅ Invalid input handling
- ✅ Missing field validation
- ✅ Web interface endpoints
- ✅ Performance testing

### Manual Testing Workflow

#### 1. Basic Functionality Test

```bash
# 1. Start server
python app.py

# 2. Test health endpoint
curl http://localhost:5000/health

# 3. Test web interface
# Open browser: http://localhost:5000

# 4. Upload test image
# Use frontend or API
```

#### 2. API Testing

```bash
# Generate test data
python image_to_base64.py

# Run comprehensive tests
python demo_api_testing.py

# Test specific scenarios
python test_api_predict.py
```

#### 3. Frontend Testing

```bash
# Open standalone frontend
start frontend-testing/index.html

# Test with different API URLs
# Test error scenarios
```

## 💻 Development

### Project Structure

```
Backend/
├── 📄 app.py                              # Main Flask application
├── 📄 config.py                           # Configuration settings
├── 📁 model/
│   └── 📄 model.h5                        # AI model file
├── 📁 frontend-testing/
│   └── 📄 index.html                      # Upload interface (standalone)
├── 📄 requirements.txt                    # Dependencies requirements
├── 📄 setup.bat                           # Main setup script
├── 📄 quick_setup.bat                     # Quick setup and run
├── 📄 venv_manager.bat                    # Interactive venv manager
├── 📄 venv_setup.ps1                      # PowerShell setup script
├── 📄 demo_api_testing.py                 # Comprehensive API testing
├── 📄 test_api_predict.py                 # Simple API testing
├── 📄 image_to_base64.py                  # Image converter utility
├── 📄 Gender_Detection_API.postman_collection.json # Postman collection
└── 📄 README.md                           # This documentation
```

### Environment Management

#### Interactive Environment Manager

```bash
venv_manager.bat
```

**Menu Options:**

1. Buat virtual environment baru
2. Aktifkan virtual environment
3. Install dependencies
4. Cek status dependencies
5. Hapus virtual environment
6. Jalankan aplikasi
7. Jalankan testing tools
8. Keluar

#### PowerShell Management

```powershell
# Setup dengan PowerShell
.\venv_setup.ps1

# Manual activation
venv\Scripts\Activate.ps1
```

### Configuration

#### config.py Settings

```python
# Model settings
MODEL_PATH = os.path.join('model', 'model.h5')
MODEL_INPUT_SIZE = (64, 64)

# API settings
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB

# Face detection settings
FACE_CASCADE_SCALE_FACTOR = 1.1
FACE_CASCADE_MIN_NEIGHBORS = 5
FACE_CASCADE_MIN_SIZE = (30, 30)
```

#### Environment Variables

```bash
# Optional environment variables
FLASK_ENV=development          # development/production
FLASK_DEBUG=1                  # Enable debug mode
SECRET_KEY=your-secret-key     # Flask secret key
```

### Adding New Features

#### 1. New API Endpoint

```python
@app.route('/api/new_endpoint', methods=['POST'])
def new_endpoint():
    # Implementation here
    return jsonify({"result": "success"})
```

#### 2. New Model

```python
def load_new_model():
    model_path = os.path.join('model', 'new_model.h5')
    new_model = tf.keras.models.load_model(model_path)
    return new_model
```

#### 3. New Testing

```python
def test_new_feature():
    # Add to demo_api_testing.py
    pass
```

### Code Quality

#### Logging

```python
import logging
logger = logging.getLogger(__name__)

# Usage
logger.info("Model loaded successfully")
logger.error(f"Error loading model: {str(e)}")
```

#### Error Handling

```python
try:
    # Operation
    pass
except Exception as e:
    logger.error(f"Error: {str(e)}")
    return jsonify({"error": "User-friendly message"}), 500
```

## 🔧 Troubleshooting

### Common Issues

#### 1. Model Loading Error

```
Error: Model file not found
```

**Solution:**

- Pastikan `model/model.h5` ada
- Check file permissions
- Verify TensorFlow installation

#### 2. OpenCV Import Error

```
ImportError: No module named 'cv2'
```

**Solution:**

```bash
pip install opencv-python
# Atau
pip install opencv-python-headless
```

#### 3. TensorFlow Version Conflict

```
TensorFlow version incompatible
```

**Solution:**

```bash
# Uninstall existing
pip uninstall tensorflow

# Install compatible version
pip install tensorflow==2.16.1
```

#### 4. Virtual Environment Issues

```
'venv\Scripts\activate' is not recognized
```

**Solution:**

```bash
# Check if venv exists
dir venv

# Recreate if needed
rmdir /s venv
python -m venv venv
```

#### 5. PowerShell Execution Policy

```
cannot be loaded because running scripts is disabled
```

**Solution:**

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### 6. Port Already in Use

```
Address already in use: Port 5000
```

**Solution:**

```bash
# Kill process using port 5000
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Atau gunakan port lain
python app.py --port 5001
```

#### 7. Face Detection Not Working

```
Could not load face cascade classifier
```

**Solution:**

- OpenCV installation issue
- Try: `pip install opencv-contrib-python`

### Performance Issues

#### 1. Slow Prediction

**Symptoms:** Response time > 5 seconds
**Solutions:**

- Check model file size
- Optimize image preprocessing
- Use TensorFlow GPU if available

#### 2. Memory Issues

**Symptoms:** Out of memory errors
**Solutions:**

- Reduce image size before processing
- Increase system RAM
- Process images in batches

#### 3. High CPU Usage

**Symptoms:** 100% CPU usage
**Solutions:**

- Limit concurrent requests
- Optimize model inference
- Use multiprocessing carefully

### Debug Mode

#### Enable Debug Logging

```python
# In app.py
logging.basicConfig(level=logging.DEBUG)

# Or set environment
FLASK_DEBUG=1
```

#### Test Individual Components

```python
# Test model loading
python -c "from app import load_model; load_model()"

# Test face detection
python -c "from app import load_face_cascade; load_face_cascade()"

# Test image processing
python -c "from app import process_image_data; print('OK')"
```

### Getting Help

#### 1. Check Logs

```bash
# View recent errors
python app.py 2>&1 | findstr "ERROR"
```

#### 2. Test Dependencies

```bash
python -c "import tensorflow, cv2, flask, numpy, PIL; print('All OK')"
```

#### 3. Verify Installation

```bash
# Run diagnostic
python demo_api_testing.py
```

## 🤝 Contributing

### Development Setup

1. Fork the repository
2. Create virtual environment: `python -m venv venv`
3. Install dependencies: `pip install -r requirements.txt`
4. Create feature branch: `git checkout -b feature/nama-fitur`
5. Make changes and test
6. Submit pull request

### Coding Standards

- Follow PEP 8 untuk Python code
- Use meaningful variable names
- Add docstrings untuk functions
- Include error handling
- Write tests untuk new features

### Testing Requirements

- All new features harus include tests
- Run `demo_api_testing.py` sebelum submit
- Test both success dan error cases
- Verify API documentation updated

### Documentation

- Update README.md untuk new features
- Add docstrings untuk new functions
- Update API documentation
- Include usage examples

---

## 📄 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- TensorFlow team untuk machine learning framework
- OpenCV team untuk computer vision library
- Flask team untuk web framework
- Contributors dan testers

---

**Happy Coding! 🚀**

For questions or issues, please check the troubleshooting section or create an issue in the repository.
#   g e n d e r _ s c a n n e r  
 