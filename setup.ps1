# Setup script for Feedback Analysis Application

Write-Host "=== Feedback Analysis Application Setup ===" -ForegroundColor Cyan
Write-Host ""

# Check Python installation
Write-Host "Checking Python installation..." -ForegroundColor Yellow
$pythonCheck = python --version 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Python found: $pythonCheck" -ForegroundColor Green
} else {
    Write-Host "✗ Python not found. Please install Python 3.10+ first." -ForegroundColor Red
    exit 1
}

# Check if API key is set
Write-Host "Checking API key..." -ForegroundColor Yellow
if ($env:GEMINI_API_KEY) {
    Write-Host "✓ GEMINI_API_KEY is set" -ForegroundColor Green
} else {
    Write-Host "✗ GEMINI_API_KEY is not set" -ForegroundColor Red
    Write-Host ""
    Write-Host "To get your Gemini API key:" -ForegroundColor Yellow
    Write-Host "1. Go to https://aistudio.google.com/app/apikey" -ForegroundColor Cyan
    Write-Host "2. Sign in with your Google account" -ForegroundColor Cyan  
    Write-Host "3. Click 'Create API Key'" -ForegroundColor Cyan
    Write-Host "4. Copy the generated key" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Then set it using:" -ForegroundColor Yellow
    Write-Host '$env:GEMINI_API_KEY = "your-api-key-here"' -ForegroundColor Green
    Write-Host ""
}

# Check directory structure
Write-Host "Checking directory structure..." -ForegroundColor Yellow
$directories = @("templates", "uploads")
foreach ($dir in $directories) {
    if (Test-Path $dir) {
        Write-Host "✓ $dir directory exists" -ForegroundColor Green
    } else {
        Write-Host "✗ $dir directory missing" -ForegroundColor Red
    }
}

# Check template files
$templates = @("templates\upload.html", "templates\dashboard.html")
foreach ($template in $templates) {
    if (Test-Path $template) {
        Write-Host "✓ $template exists" -ForegroundColor Green
    } else {
        Write-Host "✗ $template missing" -ForegroundColor Red
    }
}

Write-Host ""
Write-Host "Setup complete! To run the application:" -ForegroundColor Cyan
Write-Host "python app.py" -ForegroundColor Green
Write-Host ""
Write-Host "Then visit http://localhost:5000 in your browser" -ForegroundColor Cyan
