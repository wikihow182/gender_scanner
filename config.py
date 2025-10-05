"""
Configuration settings for Gender Detection Flask Application
"""

import os
from datetime import timedelta

class Config:
    """Base configuration class"""
    
    # Flask settings
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'gender-detection-secret-key-2024'
    
    # Upload settings
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'webp'}
    
    # Model settings
    MODEL_PATH = os.path.join('model', 'model.h5')
    MODEL_INPUT_SIZE = (64, 64)  # Input size for the model
    
    # Face detection settings
    FACE_CASCADE_SCALE_FACTOR = 1.1
    FACE_CASCADE_MIN_NEIGHBORS = 5
    FACE_CASCADE_MIN_SIZE = (30, 30)
    
    # API settings
    API_VERSION = 'v1.0'
    API_TITLE = 'Gender Detection API'
    API_DESCRIPTION = 'AI-powered gender detection from images'
    
    # Logging settings
    LOG_LEVEL = 'INFO'
    LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    
    # Performance settings
    TENSORFLOW_INTER_OP_PARALLELISM_THREADS = 2
    TENSORFLOW_INTRA_OP_PARALLELISM_THREADS = 2
    
    # Security settings
    SESSION_COOKIE_SECURE = False  # Set to True in production with HTTPS
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    PERMANENT_SESSION_LIFETIME = timedelta(hours=1)

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False
    LOG_LEVEL = 'DEBUG'

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False
    SESSION_COOKIE_SECURE = True
    LOG_LEVEL = 'WARNING'

class TestingConfig(Config):
    """Testing configuration"""
    DEBUG = True
    TESTING = True
    WTF_CSRF_ENABLED = False
    LOG_LEVEL = 'DEBUG'

# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}

def get_config():
    """Get configuration based on environment"""
    env = os.environ.get('FLASK_ENV', 'development')
    return config.get(env, config['default'])

# Gender prediction settings
GENDER_LABELS = {
    0: 'female',
    1: 'male'
}

GENDER_LABELS_ID = {
    'female': 'perempuan',
    'male': 'laki-laki'
}

# Image processing constants
IMAGE_PREPROCESSING = {
    'resize_method': 'LANCZOS',  # PIL resize method
    'normalize_range': (0.0, 1.0),  # Normalization range
    'color_mode': 'RGB',  # Color mode for processing
    'quality': 95  # JPEG quality for saving
}

# API response templates
API_RESPONSES = {
    'success': {
        'format': {
            'prediksi': 'string',
            'confidence': 'float',
            'faces_detected': 'integer'
        }
    },
    'error': {
        'format': {
            'error': 'string'
        }
    }
}

# Error messages
ERROR_MESSAGES = {
    'no_image_data': 'Field image_data diperlukan',
    'invalid_image_format': 'Format gambar tidak valid',
    'no_face_detected': 'Tidak terdeteksi wajah pada gambar',
    'model_prediction_failed': 'Gagal melakukan prediksi',
    'file_too_large': 'File terlalu besar. Maksimal 16MB',
    'no_file_uploaded': 'Tidak ada file yang diunggah',
    'invalid_file_type': 'Format file tidak didukung',
    'processing_error': 'Terjadi kesalahan saat memproses gambar',
    'server_error': 'Terjadi kesalahan server internal',
    'model_not_loaded': 'Model tidak dapat dimuat',
    'cascade_not_loaded': 'Face cascade tidak dapat dimuat',
    'camera_permission_denied': 'Tidak dapat mengakses camera',
    'invalid_request': 'Request tidak valid',
    'empty_image_data': 'Data gambar tidak boleh kosong'
}

# Success messages
SUCCESS_MESSAGES = {
    'model_loaded': 'Model berhasil dimuat',
    'cascade_loaded': 'Face cascade berhasil dimuat',
    'prediction_success': 'Prediksi berhasil',
    'image_processed': 'Gambar berhasil diproses'
}

# HTML templates configuration
HTML_CONFIG = {
    'page_title': 'Gender Detection AI',
    'app_name': 'Gender Detection',
    'app_description': 'AI-powered gender detection menggunakan deep learning',
    'upload_page_title': 'Upload Image - Gender Detection',
    'max_file_size_mb': 16,
    'supported_formats': ['JPG', 'JPEG', 'PNG', 'GIF', 'BMP', 'WEBP']
}

# API documentation
API_DOCS = {
    'endpoints': {
        '/': {
            'method': 'GET',
            'description': 'Homepage dengan interface upload gambar',
            'returns': 'HTML page'
        },
        '/health': {
            'method': 'GET',
            'description': 'Health check endpoint',
            'returns': 'JSON dengan status aplikasi'
        },
        '/api/predict': {
            'method': 'POST',
            'description': 'Main API untuk prediksi gender',
            'content_type': 'application/json',
            'body': {
                'image_data': 'base64 encoded image string'
            },
            'returns': {
                'success': {
                    'prediksi': 'laki-laki/perempuan',
                    'confidence': 'float 0-1',
                    'faces_detected': 'integer'
                },
                'error': {
                    'error': 'error message string'
                }
            }
        },
        '/upload': {
            'method': 'POST',
            'description': 'Upload file untuk web interface',
            'content_type': 'multipart/form-data',
            'returns': 'JSON dengan hasil prediksi'
        }
    }
}