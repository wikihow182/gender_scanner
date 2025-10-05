@echo off
echo ========================================
echo Gender Detection Flask Application Setup
echo ========================================
echo.

:: Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python tidak ditemukan!
    echo Pastikan Python sudah terinstall dan ada di PATH
    pause
    exit /b 1
)

echo ✓ Python ditemukan
echo.

:: Create virtual environment
echo [1/5] Membuat virtual environment...
if exist "venv" (
    echo Virtual environment sudah ada, akan dihapus dan dibuat ulang...
    rmdir /s /q venv
)

python -m venv venv
if %errorlevel% neq 0 (
    echo Error: Gagal membuat virtual environment
    pause
    exit /b 1
)

echo ✓ Virtual environment berhasil dibuat
echo.

:: Activate virtual environment
echo [2/5] Mengaktifkan virtual environment...
call venv\Scripts\activate.bat
if %errorlevel% neq 0 (
    echo Error: Gagal mengaktifkan virtual environment
    pause
    exit /b 1
)

echo ✓ Virtual environment diaktifkan
echo.

:: Upgrade pip
echo [3/5] Mengupgrade pip...
python -m pip install --upgrade pip
echo.

:: Install requirements
echo [4/5] Menginstall dependencies...
echo Menginstall dengan requirements.txt...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Error: Gagal menginstall dependencies
    echo Coba install manual dengan:
    echo pip install flask tensorflow opencv-python pillow numpy
    pause
    exit /b 1
)

echo ✓ Dependencies berhasil diinstall
echo.

:: Check model file
echo [5/5] Mengecek file model...
if not exist "model\model.h5" (
    echo WARNING: File model.h5 tidak ditemukan di folder model/
    echo Pastikan file model sudah ada sebelum menjalankan aplikasi
    echo.
)

echo ========================================
echo Setup berhasil!
echo ========================================
echo.
echo Untuk menjalankan aplikasi:
echo 1. Aktifkan virtual environment: venv\Scripts\activate
echo 2. Jalankan aplikasi: python app.py
echo.
echo File yang tersedia:
echo - app.py (aplikasi utama)
echo - frontend-testing/ (testing interface)
echo - setup scripts dan testing tools
echo.
pause