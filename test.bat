@echo off
echo ========================================
echo COVID-19 Testing Management System
echo Running Test Suite...
echo ========================================
echo.

call venv\Scripts\activate
python manage.py test covid --verbosity=2

echo.
echo ========================================
echo Test execution completed!
echo ========================================
pause

