"""
Image to Base64 Converter
Utility untuk convert gambar ke base64 untuk testing API
"""

import base64
import os
import json
from PIL import Image
import io

def convert_image_to_base64(image_path):
    """Convert image file to base64 string"""
    try:
        with open(image_path, 'rb') as image_file:
            encoded_string = base64.b64encode(image_file.read()).decode('utf-8')
            return encoded_string
    except Exception as e:
        print(f"Error converting image: {str(e)}")
        return None

def convert_pil_to_base64(image, format='JPEG', quality=95):
    """Convert PIL Image to base64"""
    buffer = io.BytesIO()
    if image.mode in ('RGBA', 'LA'):
        # Convert RGBA to RGB
        rgb_image = Image.new('RGB', image.size, (255, 255, 255))
        rgb_image.paste(image, mask=image.split()[-1] if image.mode == 'RGBA' else None)
        image = rgb_image
    
    image.save(buffer, format=format, quality=quality)
    encoded_string = base64.b64encode(buffer.getvalue()).decode('utf-8')
    return encoded_string

def create_test_json(image_base64, output_file):
    """Create JSON file for API testing"""
    json_data = {
        "image_data": image_base64
    }
    
    with open(output_file, 'w') as f:
        json.dump(json_data, f, indent=2)
    
    print(f"JSON file created: {output_file}")

def list_image_files(directory):
    """List all image files in directory"""
    image_extensions = ('.png', '.jpg', '.jpeg', '.gif', '.bmp', '.webp', '.tiff')
    image_files = []
    
    if not os.path.exists(directory):
        return image_files
    
    for file in os.listdir(directory):
        if file.lower().endswith(image_extensions):
            image_files.append(file)
    
    return sorted(image_files)

def main():
    print("Image to Base64 Converter")
    print("=" * 40)
    print()
    
    while True:
        print("Pilih opsi:")
        print("[1] Convert file gambar ke base64")
        print("[2] Convert dari imgs folder")
        print("[3] Create test image dan convert")
        print("[4] Batch convert semua gambar di folder")
        print("[5] Keluar")
        print()
        
        choice = input("Pilihan (1-5): ").strip()
        
        if choice == "1":
            # Convert single file
            file_path = input("Masukkan path file gambar: ").strip()
            if not os.path.exists(file_path):
                print("File tidak ditemukan!")
                continue
            
            base64_string = convert_image_to_base64(file_path)
            if base64_string:
                output_choice = input("Simpan ke file JSON? (y/n): ").strip().lower()
                if output_choice == 'y':
                    filename = input("Nama file output (tanpa .json): ").strip()
                    if not filename:
                        filename = "test_image"
                    create_test_json(base64_string, f"{filename}.json")
                else:
                    print("\nBase64 String:")
                    print("-" * 50)
                    print(base64_string[:100] + "..." if len(base64_string) > 100 else base64_string)
                    print("-" * 50)
                    print(f"Length: {len(base64_string)} characters")
        
        elif choice == "2":
            # Convert from imgs folder
            imgs_folder = "imgs"
            if not os.path.exists(imgs_folder):
                print("Folder 'imgs' tidak ditemukan!")
                continue
            
            image_files = list_image_files(imgs_folder)
            if not image_files:
                print("Tidak ada file gambar di folder 'imgs'!")
                continue
            
            print(f"\nFile gambar di folder '{imgs_folder}':")
            for i, file in enumerate(image_files, 1):
                print(f"[{i}] {file}")
            print()
            
            try:
                file_index = int(input("Pilih file (nomor): ")) - 1
                if 0 <= file_index < len(image_files):
                    selected_file = os.path.join(imgs_folder, image_files[file_index])
                    base64_string = convert_image_to_base64(selected_file)
                    
                    if base64_string:
                        filename = os.path.splitext(image_files[file_index])[0]
                        create_test_json(base64_string, f"{filename}_base64.json")
                        print(f"Berhasil convert {image_files[file_index]}")
                        print(f"Base64 length: {len(base64_string)} characters")
                else:
                    print("Nomor file tidak valid!")
            except ValueError:
                print("Input tidak valid!")
        
        elif choice == "3":
            # Create test image
            print("\nCreate Test Image")
            print("Pilih warna:")
            print("[1] Putih")
            print("[2] Hitam") 
            print("[3] Merah")
            print("[4] Hijau")
            print("[5] Biru")
            print("[6] Custom RGB")
            
            color_choice = input("Pilih warna (1-6): ").strip()
            
            colors = {
                "1": (255, 255, 255),  # White
                "2": (0, 0, 0),        # Black
                "3": (255, 0, 0),      # Red
                "4": (0, 255, 0),      # Green
                "5": (0, 0, 255),      # Blue
            }
            
            if color_choice in colors:
                color = colors[color_choice]
            elif color_choice == "6":
                try:
                    r = int(input("Red (0-255): "))
                    g = int(input("Green (0-255): "))
                    b = int(input("Blue (0-255): "))
                    color = (r, g, b)
                except ValueError:
                    print("Input RGB tidak valid!")
                    continue
            else:
                print("Pilihan tidak valid!")
                continue
            
            # Get size
            try:
                width = int(input("Width (default 200): ") or "200")
                height = int(input("Height (default 200): ") or "200")
            except ValueError:
                print("Input size tidak valid!")
                continue
            
            # Create image
            image = Image.new('RGB', (width, height), color)
            base64_string = convert_pil_to_base64(image)
            
            filename = input("Nama file output (tanpa .json): ").strip()
            if not filename:
                filename = f"test_image_{width}x{height}"
            
            create_test_json(base64_string, f"{filename}.json")
            print(f"Test image berhasil dibuat: {width}x{height} px")
            print(f"Base64 length: {len(base64_string)} characters")
        
        elif choice == "4":
            # Batch convert
            folder_path = input("Masukkan path folder (default: imgs): ").strip()
            if not folder_path:
                folder_path = "imgs"
            
            if not os.path.exists(folder_path):
                print(f"Folder '{folder_path}' tidak ditemukan!")
                continue
            
            image_files = list_image_files(folder_path)
            if not image_files:
                print(f"Tidak ada file gambar di folder '{folder_path}'!")
                continue
            
            output_folder = input("Folder output (default: converted): ").strip()
            if not output_folder:
                output_folder = "converted"
            
            os.makedirs(output_folder, exist_ok=True)
            
            print(f"\n🔄 Converting {len(image_files)} files...")
            success_count = 0
            
            for file in image_files:
                file_path = os.path.join(folder_path, file)
                base64_string = convert_image_to_base64(file_path)
                
                if base64_string:
                    filename = os.path.splitext(file)[0]
                    output_path = os.path.join(output_folder, f"{filename}_base64.json")
                    create_test_json(base64_string, output_path)
                    success_count += 1
                    print(f"OK {file}")
                else:
                    print(f"FAIL {file}")
            
            print(f"\nConversion completed: {success_count}/{len(image_files)} files")
        
        elif choice == "5":
            print("Terima kasih!")
            break
        
        else:
            print("Pilihan tidak valid!")
        
        print("\n" + "="*40 + "\n")

if __name__ == "__main__":
    main()