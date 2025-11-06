# COVID-19 Testing Management System

A comprehensive Django-based web application for managing COVID-19 test registrations, status tracking, and reporting with role-based access control.

## 🎯 Project Overview

This system manages COVID-19 test bookings with two types of users:
- **Admin (Lab Manager)**: Manages phlebotomists, assigns tests, updates results, and generates reports
- **User (Patient)**: Books tests, tracks status, and views results

## ✨ Features

### For Patients (Users)
- User registration and authentication
- Book COVID-19 tests online
- Track test status (Pending → Assigned → Collected → Completed)
- View test results securely
- Search reports by order number, name, or mobile number
- Real-time notifications for status updates

### For Admin (Lab Manager)
- Admin dashboard with statistics
- Manage phlebotomists (CRUD operations)
- Assign tests to phlebotomists
- Update test status and results
- Generate reports with filters (date range, search)
- View notifications for new test requests
- Complete test lifecycle management

## 🛠️ Tech Stack

- **Framework**: Django 5.x
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Database**: SQLite (local development)
- **Authentication**: Django built-in auth system
- **Validation**: RegexValidator for form inputs
- **Icons**: Bootstrap Icons

## 📁 Project Structure

```
covid19_project/
│
├── covid/                          # Main application
│   ├── management/
│   │   └── commands/
│   │       └── seed_data.py       # Database seeding command
│   ├── static/covid/
│   │   └── css/
│   │       └── style.css          # Custom styles
│   ├── templates/covid/           # HTML templates
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── user_dashboard.html
│   │   ├── admin_dashboard.html
│   │   ├── book_test.html
│   │   ├── view_report.html
│   │   ├── manage_phlebotomist.html
│   │   ├── assign_test.html
│   │   ├── generate_report.html
│   │   └── notifications.html
│   ├── models.py                  # Database models
│   ├── views.py                   # View functions
│   ├── forms.py                   # Form classes
│   ├── urls.py                    # URL routing
│   ├── admin.py                   # Admin configuration
│   └── tests.py                   # Comprehensive test suite
│
├── covid19_project/               # Project configuration
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── manage.py
├── requirements.txt
├── README.md
└── db.sqlite3
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone or Download the Project

```bash
cd D:\LP4
```

### Step 2: Create Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 5: Seed Database with Sample Data

```bash
python manage.py seed_data
```

This command will create:
- 1 Admin user
- 3 Regular users
- 3 Phlebotomists
- 5 Sample COVID-19 tests
- Related notifications

### Step 6: Run Development Server

```bash
python manage.py runserver
```

Access the application at: **http://127.0.0.1:8000/**

## 🔐 Default Login Credentials

### Admin Account
- **Username**: `admin`
- **Password**: `admin123`

### User Accounts
1. **Username**: `john_doe` | **Password**: `password123`
2. **Username**: `jane_smith` | **Password**: `password123`
3. **Username**: `michael_brown` | **Password**: `password123`

## 📊 Database Models

### 1. Phlebotomist
- Name, Email, Phone, Area
- Handles sample collection

### 2. CovidTest
- User (Foreign Key)
- Phlebotomist (Foreign Key)
- Order Number (Unique, Auto-generated)
- Patient Details (Name, Mobile, Address)
- Status (Pending/Assigned/Collected/Completed)
- Result (Positive/Negative)
- Timestamps

### 3. Notification
- Message
- Linked Test
- User (for user notifications)
- Seen Status
- Timestamp

## 🌐 URL Endpoints

| Endpoint | View | Description | Access |
|----------|------|-------------|--------|
| `/` | home | Homepage | Public |
| `/register/` | register_user | User registration | Public |
| `/login/` | login_user | User login | Public |
| `/logout/` | logout_user | User logout | Authenticated |
| `/dashboard/` | user_dashboard | User dashboard | User |
| `/book-test/` | book_test | Book COVID-19 test | User |
| `/view-report/` | view_report | Search & view reports | User |
| `/notifications/` | view_notifications | View notifications | Authenticated |
| `/admin-dashboard/` | admin_dashboard | Admin overview | Admin |
| `/phlebotomist/` | manage_phlebotomist | Manage phlebotomists | Admin |
| `/assign-test/<id>/` | assign_test | Assign/update test | Admin |
| `/generate-report/` | generate_report | Generate reports | Admin |

## ✅ Testing

### Run All Tests

```bash
python manage.py test covid
```

### Test Coverage

The test suite includes:

1. **Regex Validation Tests**
   - Email validation
   - Phone number validation
   - Name validation (letters only)
   - Hostname validation
   - URL validation
   - String exclusion patterns

2. **Model Tests**
   - Model creation
   - Field validation
   - Unique constraints
   - Relationships

3. **Form Tests**
   - Valid form submissions
   - Invalid data handling
   - Regex validation integration

4. **View Tests**
   - Page load tests (200 status)
   - Authentication requirements (302 redirect)
   - Authorization checks (403 forbidden)
   - Template rendering

5. **Integration Tests**
   - Complete user flows
   - End-to-end workflows

### Run Specific Test Classes

```bash
# Regex validation tests
python manage.py test covid.tests.RegexValidationTests

# Model tests
python manage.py test covid.tests.ModelTests

# Form tests
python manage.py test covid.tests.FormTests

# View tests
python manage.py test covid.tests.ViewTests

# Integration tests
python manage.py test covid.tests.IntegrationTests
```

## 🎨 UI Features

- **Responsive Design**: Works on desktop, tablet, and mobile
- **Bootstrap 5**: Modern and clean interface
- **Color-Coded Status**: Visual status indicators
- **Icon Integration**: Bootstrap Icons for better UX
- **Interactive Cards**: Hover effects and animations
- **Form Validation**: Real-time feedback
- **Print Support**: Print-friendly report pages

## 📝 Form Validations

All forms include RegexValidator for:
- **Email**: Standard email format
- **Phone**: 9-15 digits with optional + prefix
- **Name**: Letters and spaces only
- **Passwords**: Django's built-in validators

## 🔔 Notifications System

- Automatic notifications for new test bookings (Admin)
- Status update notifications (User)
- Result notifications (User)
- Unread notification badges in navbar

## 📈 Reports & Analytics

Admin can generate reports with:
- **Date Range Filter**: View tests between specific dates
- **Search Filter**: By order number, name, or mobile
- **Statistics Dashboard**: Total, pending, assigned, collected, completed tests
- **Result Breakdown**: Positive vs Negative counts
- **Export-ready Format**: Print functionality

## 🔒 Security Features

- Password hashing (Django's PBKDF2)
- CSRF protection
- SQL injection prevention (ORM)
- XSS protection (template escaping)
- Authentication required for sensitive routes
- Role-based access control

## 🐛 Common Issues & Solutions

### Issue: "No module named 'covid'"
**Solution**: Make sure you're in the project directory and virtual environment is activated.

### Issue: "Table doesn't exist"
**Solution**: Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

### Issue: "Static files not loading"
**Solution**: Run collectstatic (if needed):
```bash
python manage.py collectstatic
```

### Issue: "Permission denied" for admin views
**Solution**: Login with admin account or create superuser:
```bash
python manage.py createsuperuser
```

## 🎓 STQA Project Components

This project fulfills STQA requirements with:
1. ✅ Regex validation implementation
2. ✅ Comprehensive test suite
3. ✅ Unit tests for models, forms, views
4. ✅ Integration tests
5. ✅ Validation tests (email, phone, URL, etc.)
6. ✅ Test coverage report

## 📦 Dependencies

```
Django>=5.0,<6.0
pillow>=10.0.0
```

## 👥 Development Team

This project was developed as part of the STQA (Software Testing and Quality Assurance) curriculum.

## 📄 License

This project is developed for educational purposes.

## 🤝 Contributing

This is an academic project. For improvements or suggestions, please contact the development team.

## 📞 Support

For any issues or questions:
1. Check the Common Issues section above
2. Review Django documentation: https://docs.djangoproject.com/
3. Check Bootstrap documentation: https://getbootstrap.com/

## 🎉 Acknowledgments

- Django Framework
- Bootstrap 5
- Bootstrap Icons
- Python Community

---

**Made with ❤️ for STQA Project**

*Stay Safe, Get Tested!*

