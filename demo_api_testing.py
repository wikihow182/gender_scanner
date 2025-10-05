"""
Demo API Testing for Gender Detection Flask Application
Comprehensive testing script dengan berbagai test cases
"""

import requests
import base64
import json
import time
import os
from PIL import Image
import io

class GenderDetectionAPITester:
    def __init__(self, base_url="http://localhost:5000"):
        self.base_url = base_url
        self.session = requests.Session()
        self.test_results = []
        
    def log_test(self, test_name, success, message, response_time=None):
        """Log test results"""
        result = {
            "test": test_name,
            "success": success,
            "message": message,
            "response_time": response_time,
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        self.test_results.append(result)
        
        status = "PASS" if success else "FAIL"
        time_info = f" ({response_time:.2f}s)" if response_time else ""
        print(f"{status} {test_name}{time_info}")
        print(f"    {message}")
        print()
    
    def create_test_image(self, color=(255, 255, 255), size=(200, 200)):
        """Create a test image"""
        img = Image.new('RGB', size, color)
        buffer = io.BytesIO()
        img.save(buffer, format='JPEG')
        return base64.b64encode(buffer.getvalue()).decode('utf-8')
    
    def load_image_from_file(self, file_path):
        """Load image from file and convert to base64"""
        try:
            with open(file_path, 'rb') as f:
                return base64.b64encode(f.read()).decode('utf-8')
        except Exception as e:
            return None
    
    def test_health_endpoint(self):
        """Test health check endpoint"""
        try:
            start_time = time.time()
            response = self.session.get(f"{self.base_url}/health")
            response_time = time.time() - start_time
            
            if response.status_code == 200:
                data = response.json()
                self.log_test(
                    "Health Check", 
                    True, 
                    f"Server healthy - Status: {data.get('status', 'unknown')}", 
                    response_time
                )
                return True
            else:
                self.log_test("Health Check", False, f"HTTP {response.status_code}")
                return False
        except Exception as e:
            self.log_test("Health Check", False, f"Connection error: {str(e)}")
            return False
    
    def test_api_predict_valid_image(self):
        """Test API predict with valid image"""
        try:
            # Create test image
            test_image = self.create_test_image()
            
            payload = {"image_data": test_image}
            
            start_time = time.time()
            response = self.session.post(
                f"{self.base_url}/api/predict",
                json=payload,
                headers={"Content-Type": "application/json"}
            )
            response_time = time.time() - start_time
            
            if response.status_code == 200:
                data = response.json()
                if "prediksi" in data and "confidence" in data:
                    self.log_test(
                        "API Predict - Valid Image",
                        True,
                        f"Prediction: {data['prediksi']}, Confidence: {data['confidence']:.2f}",
                        response_time
                    )
                    return True
                else:
                    self.log_test(
                        "API Predict - Valid Image",
                        False,
                        f"Invalid response format: {data}"
                    )
                    return False
            else:
                data = response.json() if response.headers.get('content-type') == 'application/json' else response.text
                self.log_test(
                    "API Predict - Valid Image",
                    False,
                    f"HTTP {response.status_code}: {data}"
                )
                return False
        except Exception as e:
            self.log_test("API Predict - Valid Image", False, f"Error: {str(e)}")
            return False
    
    def test_api_predict_invalid_image(self):
        """Test API predict with invalid base64"""
        try:
            payload = {"image_data": "invalid_base64_data"}
            
            start_time = time.time()
            response = self.session.post(
                f"{self.base_url}/api/predict",
                json=payload
            )
            response_time = time.time() - start_time
            
            if response.status_code == 400:
                data = response.json()
                self.log_test(
                    "API Predict - Invalid Image",
                    True,
                    f"Correctly rejected invalid image: {data.get('error', 'Unknown error')}",
                    response_time
                )
                return True
            else:
                self.log_test(
                    "API Predict - Invalid Image",
                    False,
                    f"Should return 400, got {response.status_code}"
                )
                return False
        except Exception as e:
            self.log_test("API Predict - Invalid Image", False, f"Error: {str(e)}")
            return False
    
    def test_api_predict_missing_field(self):
        """Test API predict with missing image_data field"""
        try:
            payload = {"wrong_field": "some_data"}
            
            start_time = time.time()
            response = self.session.post(
                f"{self.base_url}/api/predict",
                json=payload
            )
            response_time = time.time() - start_time
            
            if response.status_code == 400:
                data = response.json()
                self.log_test(
                    "API Predict - Missing Field",
                    True,
                    f"Correctly rejected missing field: {data.get('error', 'Unknown error')}",
                    response_time
                )
                return True
            else:
                self.log_test(
                    "API Predict - Missing Field",
                    False,
                    f"Should return 400, got {response.status_code}"
                )
                return False
        except Exception as e:
            self.log_test("API Predict - Missing Field", False, f"Error: {str(e)}")
            return False
    
    def test_api_predict_empty_data(self):
        """Test API predict with empty image data"""
        try:
            payload = {"image_data": ""}
            
            start_time = time.time()
            response = self.session.post(
                f"{self.base_url}/api/predict",
                json=payload
            )
            response_time = time.time() - start_time
            
            if response.status_code == 400:
                data = response.json()
                self.log_test(
                    "API Predict - Empty Data",
                    True,
                    f"Correctly rejected empty data: {data.get('error', 'Unknown error')}",
                    response_time
                )
                return True
            else:
                self.log_test(
                    "API Predict - Empty Data",
                    False,
                    f"Should return 400, got {response.status_code}"
                )
                return False
        except Exception as e:
            self.log_test("API Predict - Empty Data", False, f"Error: {str(e)}")
            return False
    
    def test_invalid_content_type(self):
        """Test API with invalid content type"""
        try:
            start_time = time.time()
            response = self.session.post(
                f"{self.base_url}/api/predict",
                data="not json data",
                headers={"Content-Type": "text/plain"}
            )
            response_time = time.time() - start_time
            
            if response.status_code == 400:
                self.log_test(
                    "Invalid Content Type",
                    True,
                    "Correctly rejected non-JSON content",
                    response_time
                )
                return True
            else:
                self.log_test(
                    "Invalid Content Type",
                    False,
                    f"Should return 400, got {response.status_code}"
                )
                return False
        except Exception as e:
            self.log_test("Invalid Content Type", False, f"Error: {str(e)}")
            return False
    
    def test_web_interface_endpoints(self):
        """Test web interface endpoints"""
        try:
            # Test homepage
            start_time = time.time()
            response = self.session.get(f"{self.base_url}/")
            response_time = time.time() - start_time
            
            if response.status_code == 200 and "Gender Detection" in response.text:
                self.log_test(
                    "Homepage Endpoint",
                    True,
                    "Homepage loaded successfully",
                    response_time
                )
                return True
            else:
                self.log_test(
                    "Homepage Endpoint",
                    False,
                    f"HTTP {response.status_code} or content missing"
                )
                return False
        except Exception as e:
            self.log_test("Web Interface Endpoints", False, f"Error: {str(e)}")
            return False
    
    def test_file_from_imgs_folder(self):
        """Test with actual image file from imgs folder"""
        imgs_folder = "imgs"
        if not os.path.exists(imgs_folder):
            self.log_test(
                "Test Real Image File",
                False,
                "imgs folder not found"
            )
            return False
        
        # Look for image files
        image_files = []
        for file in os.listdir(imgs_folder):
            if file.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp')):
                image_files.append(file)
        
        if not image_files:
            self.log_test(
                "Test Real Image File",
                False,
                "No image files found in imgs folder"
            )
            return False
        
        # Test with first image found
        test_file = os.path.join(imgs_folder, image_files[0])
        image_data = self.load_image_from_file(test_file)
        
        if not image_data:
            self.log_test(
                "Test Real Image File",
                False,
                f"Could not load image: {test_file}"
            )
            return False
        
        try:
            payload = {"image_data": image_data}
            
            start_time = time.time()
            response = self.session.post(
                f"{self.base_url}/api/predict",
                json=payload
            )
            response_time = time.time() - start_time
            
            if response.status_code == 200:
                data = response.json()
                self.log_test(
                    "Test Real Image File",
                    True,
                    f"File: {image_files[0]} | Prediction: {data.get('prediksi', 'N/A')} | Confidence: {data.get('confidence', 0):.2f}",
                    response_time
                )
                return True
            else:
                data = response.json() if response.headers.get('content-type') == 'application/json' else response.text
                self.log_test(
                    "Test Real Image File",
                    False,
                    f"HTTP {response.status_code}: {data}"
                )
                return False
        except Exception as e:
            self.log_test("Test Real Image File", False, f"Error: {str(e)}")
            return False
    
    def run_all_tests(self):
        """Run all tests"""
        print("Starting Gender Detection API Tests")
        print("=" * 50)
        print()
        
        # Test server connectivity first
        if not self.test_health_endpoint():
            print("Server tidak dapat diakses. Pastikan Flask app berjalan di", self.base_url)
            return
        
        # Run all tests
        tests = [
            self.test_api_predict_valid_image,
            self.test_api_predict_invalid_image,
            self.test_api_predict_missing_field,
            self.test_api_predict_empty_data,
            self.test_invalid_content_type,
            self.test_web_interface_endpoints,
            self.test_file_from_imgs_folder
        ]
        
        for test in tests:
            test()
        
        # Summary
        print("=" * 50)
        print("TEST SUMMARY")
        print("=" * 50)
        
        passed = sum(1 for result in self.test_results if result["success"])
        total = len(self.test_results)
        
        print(f"Total Tests: {total}")
        print(f"Passed: {passed}")
        print(f"Failed: {total - passed}")
        print(f"Success Rate: {(passed/total)*100:.1f}%")
        print()
        
        # Show failed tests
        failed_tests = [result for result in self.test_results if not result["success"]]
        if failed_tests:
            print("FAILED TESTS:")
            for test in failed_tests:
                print(f"  - {test['test']}: {test['message']}")
            print()
        
        # Performance summary
        timed_tests = [result for result in self.test_results if result["response_time"]]
        if timed_tests:
            avg_response_time = sum(test["response_time"] for test in timed_tests) / len(timed_tests)
            print(f"Average Response Time: {avg_response_time:.2f}s")
            print()
        
        print("Testing completed!")
    
    def save_results_to_file(self, filename="test_results.json"):
        """Save test results to JSON file"""
        with open(filename, 'w') as f:
            json.dump(self.test_results, f, indent=2)
        print(f"Test results saved to {filename}")

if __name__ == "__main__":
    print("Gender Detection API Tester")
    print("=" * 30)
    
    # Get API URL from user
    api_url = input("Masukkan API URL (default: http://localhost:5000): ").strip()
    if not api_url:
        api_url = "http://localhost:5000"
    
    print(f"Testing API at: {api_url}")
    print()
    
    # Create tester and run tests
    tester = GenderDetectionAPITester(api_url)
    tester.run_all_tests()
    
    # Ask if user wants to save results
    save_results = input("Simpan hasil test ke file? (y/n): ").strip().lower()
    if save_results == 'y':
        tester.save_results_to_file()
    
    input("\nTekan Enter untuk keluar...")