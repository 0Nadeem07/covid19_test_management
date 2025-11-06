@echo off
echo ========================================
echo COVID-19 Testing Management System
echo Automated Setup Script
echo ========================================
echo.

echo [1/6] Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    pause
    exit /b 1
)
echo Virtual environment created successfully!
echo.

echo [2/6] Activating virtual environment...
call venv\Scripts\activate
echo.

echo [3/6] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo Dependencies installed successfully!
echo.

echo [4/6] Running database migrations...
python manage.py makemigrations
python manage.py migrate
if errorlevel 1 (
    echo ERROR: Failed to run migrations
    pause
    exit /b 1
)
echo Migrations completed successfully!
echo.

echo [5/6] Seeding database with sample data...
python manage.py seed_data
if errorlevel 1 (
    echo ERROR: Failed to seed database
    pause
    exit /b 1
)
echo.

echo [6/6] Setup completed successfully!
echo ========================================
echo.
echo You can now run the application with:
echo   python manage.py runserver
echo.
echo Then open your browser and go to:
echo   http://127.0.0.1:8000/
echo.
echo Login credentials are in README.md
echo ========================================
pause

