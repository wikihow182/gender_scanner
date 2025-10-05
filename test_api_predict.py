"""
Test API Predict - Simple testing script
Script sederhana untuk test API predict endpoint
"""

import requests
import json
import base64
import os
from PIL import Image
import io

def create_simple_test_image():
    """Create a simple test image"""
    img = Image.new('RGB', (100, 100), color=(255, 255, 255))
    buffer = io.BytesIO()
    img.save(buffer, format='JPEG')
    return base64.b64encode(buffer.getvalue()).decode('utf-8')

def test_api_predict(api_url, image_data):
    """Test the API predict endpoint"""
    payload = {"image_data": image_data}
    
    try:
        print(f"Sending request to: {api_url}")
        print(f"Payload size: {len(json.dumps(payload))} bytes")
        print("⏳ Waiting for response...\n")
        
        response = requests.post(
            api_url,
            json=payload,
            headers={"Content-Type": "application/json"},
            timeout=30
        )
        
        print(f"Response Status: {response.status_code}")
        print(f"Response Headers: {dict(response.headers)}")
        print()
        
        if response.status_code == 200:
            data = response.json()
            print("SUCCESS!")
            print("-" * 30)
            print(f"Prediksi: {data.get('prediksi', 'N/A')}")
            print(f"Confidence: {data.get('confidence', 0):.3f}")
            print(f"Faces Detected: {data.get('faces_detected', 'N/A')}")
            print("-" * 30)
            return True
        else:
            print("ERROR!")
            print("-" * 30)
            try:
                error_data = response.json()
                print(f"Error: {error_data.get('error', 'Unknown error')}")
            except:
                print(f"Raw response: {response.text}")
            print("-" * 30)
            return False
            
    except requests.exceptions.ConnectionError:
        print("CONNECTION ERROR!")
        print("Server tidak dapat dijangkau. Pastikan Flask app berjalan.")
        return False
    except requests.exceptions.Timeout:
        print("TIMEOUT ERROR!")
        print("Request timeout. Server mungkin terlalu lambat.")
        return False
    except Exception as e:
        print(f"UNEXPECTED ERROR: {str(e)}")
        return False

def load_image_from_file(file_path):
    """Load image from file"""
    try:
        with open(file_path, 'rb') as f:
            return base64.b64encode(f.read()).decode('utf-8')
    except Exception as e:
        print(f"Error loading image: {str(e)}")
        return None

def main():
    print("API Predict Tester")
    print("=" * 30)
    print()
    
    # Get API URL
    api_url = input("API URL (default: http://localhost:5000/api/predict): ").strip()
    if not api_url:
        api_url = "http://localhost:5000/api/predict"
    
    print()
    print("Pilih sumber gambar:")
    print("[1] Generate test image")
    print("[2] Load dari file")
    print("[3] Load dari imgs folder")
    
    choice = input("\nPilihan (1-3): ").strip()
    
    if choice == "1":
        print("\nGenerating test image...")
        image_data = create_simple_test_image()
        print("Test image generated")
        
    elif choice == "2":
        file_path = input("Path file gambar: ").strip()
        if not os.path.exists(file_path):
            print("File tidak ditemukan!")
            return
        
        print(f"\nLoading image from: {file_path}")
        image_data = load_image_from_file(file_path)
        if not image_data:
            return
        print("Image loaded")
        
    elif choice == "3":
        imgs_folder = "imgs"
        if not os.path.exists(imgs_folder):
            print("Folder 'imgs' tidak ditemukan!")
            return
        
        # List image files
        image_files = []
        for file in os.listdir(imgs_folder):
            if file.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp')):
                image_files.append(file)
        
        if not image_files:
            print("Tidak ada file gambar di folder 'imgs'!")
            return
        
        print(f"\nFile gambar di folder '{imgs_folder}':")
        for i, file in enumerate(image_files, 1):
            print(f"[{i}] {file}")
        
        try:
            file_index = int(input("\nPilih file (nomor): ")) - 1
            if 0 <= file_index < len(image_files):
                selected_file = os.path.join(imgs_folder, image_files[file_index])
                print(f"\nLoading: {image_files[file_index]}")
                image_data = load_image_from_file(selected_file)
                if not image_data:
                    return
                print("Image loaded")
            else:
                print("Nomor file tidak valid!")
                return
        except ValueError:
            print("Input tidak valid!")
            return
    else:
        print("Pilihan tidak valid!")
        return
    
    print(f"\nBase64 data length: {len(image_data)} characters")
    print()
    
    # Test the API
    success = test_api_predict(api_url, image_data)
    
    print()
    if success:
        print("Test completed successfully!")
    else:
        print("Test failed!")
        print()
        print("Troubleshooting tips:")
        print("- Pastikan Flask server berjalan")
        print("- Periksa URL endpoint")
        print("- Cek model.h5 sudah ada di folder model/")
        print("- Lihat log server untuk error details")
    
    input("\nTekan Enter untuk keluar...")

if __name__ == "__main__":
    main()