@echo off
:menu
cls
echo ================================================
echo Virtual Environment Manager
echo Gender Detection Flask Application
echo ================================================
echo.
echo [1] Buat virtual environment baru
echo [2] Aktifkan virtual environment
echo [3] Install dependencies
echo [4] Cek status dependencies
echo [5] Hapus virtual environment
echo [6] Jalankan aplikasi
echo [7] Jalankan testing tools
echo [8] Keluar
echo.
set /p choice="Pilih opsi (1-8): "

if "%choice%"=="1" goto create_venv
if "%choice%"=="2" goto activate_venv
if "%choice%"=="3" goto install_deps
if "%choice%"=="4" goto check_deps
if "%choice%"=="5" goto delete_venv
if "%choice%"=="6" goto run_app
if "%choice%"=="7" goto run_tests
if "%choice%"=="8" goto exit

echo Pilihan tidak valid!
pause
goto menu

:create_venv
echo.
echo Membuat virtual environment...
if exist "venv" (
    echo Virtual environment sudah ada!
    set /p confirm="Hapus dan buat ulang? (y/n): "
    if /i "%confirm%"=="y" (
        rmdir /s /q venv
        echo Virtual environment lama dihapus
    ) else (
        goto menu
    )
)

python -m venv venv
if %errorlevel% neq 0 (
    echo Error: Gagal membuat virtual environment
    pause
    goto menu
)

echo ✓ Virtual environment berhasil dibuat
call venv\Scripts\activate.bat
python -m pip install --upgrade pip
echo ✓ Pip berhasil diupgrade
pause
goto menu

:activate_venv
echo.
if not exist "venv" (
    echo Virtual environment belum ada!
    echo Gunakan opsi 1 untuk membuat virtual environment
    pause
    goto menu
)

echo Mengaktifkan virtual environment...
call venv\Scripts\activate.bat
echo ✓ Virtual environment diaktifkan
echo.
echo Sekarang Anda bisa menjalankan command Python dalam environment ini
pause
goto menu

:install_deps
echo.
if not exist "venv" (
    echo Virtual environment belum ada!
    echo Gunakan opsi 1 untuk membuat virtual environment terlebih dahulu
    pause
    goto menu
)

echo Mengaktifkan virtual environment...
call venv\Scripts\activate.bat

echo.
echo Installing dependencies...
pip install -r requirements.txt

echo.
if %errorlevel% neq 0 (
    echo Error: Gagal menginstall dependencies
    echo Coba install manual dengan:
    echo pip install flask tensorflow opencv-python pillow numpy
) else (
    echo ✓ Dependencies berhasil diinstall
)
pause
goto menu

:check_deps
echo.
if not exist "venv" (
    echo Virtual environment belum ada!
    pause
    goto menu
)

echo Mengaktifkan virtual environment...
call venv\Scripts\activate.bat

echo.
echo Mengecek dependencies yang terinstall...
echo =====================================
pip list
echo.
echo Mengecek dependencies utama:
echo ============================
pip show flask tensorflow opencv-python pillow numpy
pause
goto menu

:delete_venv
echo.
if not exist "venv" (
    echo Virtual environment tidak ada!
    pause
    goto menu
)

set /p confirm="Yakin ingin menghapus virtual environment? (y/n): "
if /i "%confirm%"=="y" (
    rmdir /s /q venv
    echo ✓ Virtual environment berhasil dihapus
) else (
    echo Penghapusan dibatalkan
)
pause
goto menu

:run_app
echo.
if not exist "venv" (
    echo Virtual environment belum ada!
    echo Gunakan opsi 1 untuk setup terlebih dahulu
    pause
    goto menu
)

if not exist "model\model.h5" (
    echo WARNING: model.h5 tidak ditemukan di folder model/
    echo Aplikasi mungkin tidak berfungsi dengan baik
    set /p continue="Lanjutkan? (y/n): "
    if /i not "%continue%"=="y" goto menu
)

echo Mengaktifkan virtual environment...
call venv\Scripts\activate.bat

echo.
echo Menjalankan Gender Detection Flask App...
echo Server akan berjalan di: http://localhost:5000
echo Tekan Ctrl+C untuk menghentikan server
echo.
python app.py
pause
goto menu

:run_tests
echo.
echo Testing Tools Menu:
echo ==================
echo [1] Demo API Testing
echo [2] Image to Base64 Converter
echo [3] API Predict Test
echo [4] Buka Frontend Testing
echo [5] Kembali ke menu utama
echo.
set /p test_choice="Pilih testing tool (1-5): "

if "%test_choice%"=="1" (
    if exist "demo_api_testing.py" (
        call venv\Scripts\activate.bat
        python demo_api_testing.py
    ) else (
        echo demo_api_testing.py tidak ditemukan!
    )
) else if "%test_choice%"=="2" (
    if exist "image_to_base64.py" (
        call venv\Scripts\activate.bat
        python image_to_base64.py
    ) else (
        echo image_to_base64.py tidak ditemukan!
    )
) else if "%test_choice%"=="3" (
    if exist "test_api_predict.py" (
        call venv\Scripts\activate.bat
        python test_api_predict.py
    ) else (
        echo test_api_predict.py tidak ditemukan!
    )
) else if "%test_choice%"=="4" (
    if exist "frontend-testing\index.html" (
        start frontend-testing\index.html
        echo Frontend testing dibuka di browser
    ) else (
        echo frontend-testing\index.html tidak ditemukan!
    )
) else if "%test_choice%"=="5" (
    goto menu
) else (
    echo Pilihan tidak valid!
)
pause
goto menu

:exit
echo.
echo Terima kasih telah menggunakan Gender Detection Flask App!
echo.
pause
exit