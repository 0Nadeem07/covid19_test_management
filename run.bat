@echo off
echo ========================================
echo COVID-19 Testing Management System
echo Starting Development Server...
echo ========================================
echo.

call venv\Scripts\activate
python manage.py runserver

pause

