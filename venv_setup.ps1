# Gender Detection Flask Application Setup
# PowerShell Setup Script

Write-Host "=======================================" -ForegroundColor Green
Write-Host "Gender Detection Flask Application Setup" -ForegroundColor Green
Write-Host "=======================================" -ForegroundColor Green
Write-Host ""

# Check if Python is installed
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ Python ditemukan: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "Error: Python tidak ditemukan!" -ForegroundColor Red
    Write-Host "Pastikan Python sudah terinstall dan ada di PATH" -ForegroundColor Red
    Read-Host "Tekan Enter untuk keluar"
    exit 1
}

Write-Host ""

# Create virtual environment
Write-Host "[1/5] Membuat virtual environment..." -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Host "Virtual environment sudah ada, akan dihapus dan dibuat ulang..." -ForegroundColor Yellow
    Remove-Item -Recurse -Force venv
}

python -m venv venv
if ($LASTEXITCODE -ne 0) {
    Write-Host "Error: Gagal membuat virtual environment" -ForegroundColor Red
    Read-Host "Tekan Enter untuk keluar"
    exit 1
}

Write-Host "✓ Virtual environment berhasil dibuat" -ForegroundColor Green
Write-Host ""

# Activate virtual environment
Write-Host "[2/5] Mengaktifkan virtual environment..." -ForegroundColor Yellow
& "venv\Scripts\Activate.ps1"
if ($LASTEXITCODE -ne 0) {
    Write-Host "Error: Gagal mengaktifkan virtual environment" -ForegroundColor Red
    Write-Host "Mungkin execution policy perlu diubah:" -ForegroundColor Yellow
    Write-Host "Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser" -ForegroundColor Yellow
    Read-Host "Tekan Enter untuk keluar"
    exit 1
}

Write-Host "✓ Virtual environment diaktifkan" -ForegroundColor Green
Write-Host ""

# Upgrade pip
Write-Host "[3/5] Mengupgrade pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip
Write-Host ""

# Install requirements
Write-Host "[4/5] Menginstall dependencies..." -ForegroundColor Yellow
Write-Host "Menginstall dengan requirements.txt..." -ForegroundColor Cyan

pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) {
    Write-Host "Error: Gagal menginstall dependencies" -ForegroundColor Red
    Write-Host "Coba install manual dengan:" -ForegroundColor Yellow
    Write-Host "pip install flask tensorflow opencv-python pillow numpy" -ForegroundColor Yellow
    Read-Host "Tekan Enter untuk keluar"
    exit 1
}

Write-Host "✓ Dependencies berhasil diinstall" -ForegroundColor Green
Write-Host ""

# Check model file
Write-Host "[5/5] Mengecek file model..." -ForegroundColor Yellow
if (-not (Test-Path "model\model.h5")) {
    Write-Host "Warning: File model.h5 tidak ditemukan di folder model/" -ForegroundColor Yellow
    Write-Host "Pastikan file model sudah ada sebelum menjalankan aplikasi" -ForegroundColor Yellow
    Write-Host ""
}

Write-Host "=======================================" -ForegroundColor Green
Write-Host "Setup berhasil!" -ForegroundColor Green
Write-Host "=======================================" -ForegroundColor Green
Write-Host ""
Write-Host "Untuk menjalankan aplikasi:" -ForegroundColor Cyan
Write-Host "1. Aktifkan virtual environment: venv\Scripts\Activate.ps1" -ForegroundColor White
Write-Host "2. Jalankan aplikasi: python app.py" -ForegroundColor White
Write-Host ""
Write-Host "File yang tersedia:" -ForegroundColor Cyan
Write-Host "- app.py (aplikasi utama)" -ForegroundColor White
Write-Host "- frontend-testing/ (testing interface)" -ForegroundColor White
Write-Host "- setup scripts dan testing tools" -ForegroundColor White
Write-Host ""

# Ask if user wants to run the application
$runApp = Read-Host "Apakah Anda ingin menjalankan aplikasi sekarang? (y/n)"
if ($runApp -eq "y" -or $runApp -eq "Y") {
    Write-Host ""
    Write-Host "Menjalankan aplikasi..." -ForegroundColor Green
    Write-Host "Server akan berjalan di: http://localhost:5000" -ForegroundColor Cyan
    Write-Host "Tekan Ctrl+C untuk menghentikan server" -ForegroundColor Yellow
    Write-Host ""
    python app.py
} else {
    Read-Host "Tekan Enter untuk keluar"
}