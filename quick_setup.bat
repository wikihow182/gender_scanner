@echo off
echo =============================================
echo Quick Setup - Gender Detection Flask App
echo =============================================
echo.

:: Check if venv exists
if exist "venv" (
    echo Virtual environment sudah ada
    call venv\Scripts\activate.bat
    echo ✓ Virtual environment diaktifkan
    echo.
    
    echo Mengecek dependencies...
    pip list | findstr "tensorflow" >nul
    if %errorlevel% neq 0 (
        echo Installing dependencies...
        pip install -r requirements.txt
    ) else (
        echo ✓ Dependencies sudah terinstall
    )
    echo.
    
) else (
    echo Virtual environment belum ada, menjalankan setup lengkap...
    call setup.bat
    if %errorlevel% neq 0 (
        echo Setup gagal!
        pause
        exit /b 1
    )
    call venv\Scripts\activate.bat
)

echo ========================================
echo Menjalankan aplikasi...
echo ========================================
echo.
echo Server akan berjalan di: http://localhost:5000
echo Tekan Ctrl+C untuk menghentikan server
echo.

:: Check model file
if not exist "model\model.h5" (
    echo WARNING: model.h5 tidak ditemukan!
    echo Aplikasi mungkin tidak berfungsi dengan baik
    echo.
)

:: Run the application
python app.py