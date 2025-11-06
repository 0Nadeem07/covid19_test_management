from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from django.core.validators import ValidationError
import re
from .models import Phlebotomist, CovidTest, Notification
from .forms import UserRegistrationForm, CovidTestForm, PhlebotomistForm


class RegexValidationTests(TestCase):
    """Test suite for regex validations"""

    def test_email_validation(self):
        """Test email regex validation"""
        # Valid emails
        valid_emails = [
            'user@example.com',
            'test.user@domain.co.uk',
            'user123@test-domain.com',
            'first.last@company.org'
        ]
        
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        
        for email in valid_emails:
            self.assertTrue(
                re.match(email_pattern, email),
                f'{email} should be valid'
            )
        
        # Invalid emails
        invalid_emails = [
            'invalid.email',
            '@example.com',
            'user@',
            'user@domain',
            'user name@example.com'
        ]
        
        for email in invalid_emails:
            self.assertFalse(
                re.match(email_pattern, email),
                f'{email} should be invalid'
            )

    def test_phone_number_validation(self):
        """Test phone number regex validation"""
        phone_pattern = r'^\+?1?\d{9,15}$'
        
        # Valid phone numbers
        valid_phones = [
            '1234567890',
            '+1234567890',
            '123456789012345',
            '+123456789'
        ]
        
        for phone in valid_phones:
            self.assertTrue(
                re.match(phone_pattern, phone),
                f'{phone} should be valid'
            )
        
        # Invalid phone numbers
        invalid_phones = [
            '12345',  # Too short
            '1234567890123456',  # Too long
            'abcdefghij',  # Contains letters
            '+123-456-7890',  # Contains hyphens
            '(123) 456-7890'  # Contains special chars
        ]
        
        for phone in invalid_phones:
            self.assertFalse(
                re.match(phone_pattern, phone),
                f'{phone} should be invalid'
            )

    def test_name_validation(self):
        """Test name regex validation (letters and spaces only)"""
        name_pattern = r'^[a-zA-Z\s]+$'
        
        # Valid names
        valid_names = [
            'John Doe',
            'Jane Smith',
            'Mary Ann Johnson',
            'Robert'
        ]
        
        for name in valid_names:
            self.assertTrue(
                re.match(name_pattern, name),
                f'{name} should be valid'
            )
        
        # Invalid names
        invalid_names = [
            'John123',
            'Jane-Smith',
            'Robert@',
            'Mary.Ann',
            '123'
        ]
        
        for name in invalid_names:
            self.assertFalse(
                re.match(name_pattern, name),
                f'{name} should be invalid'
            )

    def test_hostname_validation(self):
        """Test hostname/domain regex validation"""
        hostname_pattern = r'^([a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,}$'
        
        # Valid hostnames
        valid_hosts = [
            'example.com',
            'sub.example.com',
            'test-server.domain.co.uk',
            'api.company.org'
        ]
        
        for host in valid_hosts:
            self.assertTrue(
                re.match(hostname_pattern, host),
                f'{host} should be valid'
            )
        
        # Invalid hostnames
        invalid_hosts = [
            'invalid',
            '-invalid.com',
            'invalid-.com',
            'in valid.com'
        ]
        
        for host in invalid_hosts:
            self.assertFalse(
                re.match(hostname_pattern, host),
                f'{host} should be invalid'
            )

    def test_url_validation(self):
        """Test URL regex validation"""
        url_pattern = r'^https?://([a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,}(/.*)?$'
        
        # Valid URLs
        valid_urls = [
            'http://example.com',
            'https://example.com',
            'https://www.example.com/path',
            'http://api.example.com/endpoint'
        ]
        
        for url in valid_urls:
            self.assertTrue(
                re.match(url_pattern, url),
                f'{url} should be valid'
            )
        
        # Invalid URLs
        invalid_urls = [
            'ftp://example.com',
            'example.com',
            'http:/example.com',
            'https://invalid'
        ]
        
        for url in invalid_urls:
            self.assertFalse(
                re.match(url_pattern, url),
                f'{url} should be invalid'
            )

    def test_string_exclusion(self):
        """Test string exclusion pattern (doesn't contain specific words)"""
        # Pattern to exclude strings containing 'admin' or 'root'
        exclusion_pattern = r'^(?!.*(admin|root)).*$'
        
        # Valid strings (don't contain admin or root)
        valid_strings = [
            'user123',
            'testuser',
            'normaluser',
            'johnsmith'
        ]
        
        for string in valid_strings:
            self.assertTrue(
                re.match(exclusion_pattern, string, re.IGNORECASE),
                f'{string} should be valid'
            )
        
        # Invalid strings (contain admin or root)
        invalid_strings = [
            'admin',
            'administrator',
            'root',
            'rootuser'
        ]
        
        for string in invalid_strings:
            self.assertFalse(
                re.match(exclusion_pattern, string, re.IGNORECASE),
                f'{string} should be invalid'
            )


class ModelTests(TestCase):
    """Test suite for models"""

    def setUp(self):
        """Set up test data"""
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123',
            first_name='Test',
            last_name='User'
        )
        
        self.phlebotomist = Phlebotomist.objects.create(
            name='Dr John Smith',
            email='doctor@example.com',
            phone='+1234567890',
            area='Downtown'
        )

    def test_phlebotomist_creation(self):
        """Test phlebotomist model creation"""
        self.assertEqual(self.phlebotomist.name, 'Dr John Smith')
        self.assertEqual(self.phlebotomist.email, 'doctor@example.com')
        self.assertEqual(self.phlebotomist.phone, '+1234567890')
        self.assertEqual(self.phlebotomist.area, 'Downtown')
        self.assertIsNotNone(self.phlebotomist.created_at)

    def test_covid_test_creation(self):
        """Test COVID test model creation"""
        test = CovidTest.objects.create(
            user=self.user,
            full_name='Test User',
            mobile_number='+1234567890',
            address='123 Test Street'
        )
        
        self.assertIsNotNone(test.order_number)
        self.assertTrue(test.order_number.startswith('COVID'))
        self.assertEqual(test.status, 'Pending')
        self.assertEqual(test.result, '')
        self.assertEqual(test.full_name, 'Test User')

    def test_order_number_uniqueness(self):
        """Test that order numbers are unique"""
        test1 = CovidTest.objects.create(
            user=self.user,
            full_name='Test User 1',
            mobile_number='+1234567890',
            address='123 Test Street'
        )
        
        test2 = CovidTest.objects.create(
            user=self.user,
            full_name='Test User 2',
            mobile_number='+1234567891',
            address='456 Test Avenue'
        )
        
        self.assertNotEqual(test1.order_number, test2.order_number)

    def test_notification_creation(self):
        """Test notification model creation"""
        test = CovidTest.objects.create(
            user=self.user,
            full_name='Test User',
            mobile_number='+1234567890',
            address='123 Test Street'
        )
        
        notification = Notification.objects.create(
            message='Test notification',
            linked_test=test,
            user=self.user
        )
        
        self.assertEqual(notification.message, 'Test notification')
        self.assertFalse(notification.seen)
        self.assertEqual(notification.linked_test, test)
        self.assertEqual(notification.user, self.user)


class FormTests(TestCase):
    """Test suite for forms"""

    def test_user_registration_form_valid(self):
        """Test valid user registration form"""
        form_data = {
            'username': 'newuser',
            'first_name': 'New',
            'last_name': 'User',
            'email': 'newuser@example.com',
            'password1': 'testpass123456',
            'password2': 'testpass123456'
        }
        form = UserRegistrationForm(data=form_data)
        self.assertTrue(form.is_valid())

    def test_user_registration_form_invalid_email(self):
        """Test registration form with invalid email"""
        form_data = {
            'username': 'newuser',
            'first_name': 'New',
            'last_name': 'User',
            'email': 'invalid-email',
            'password1': 'testpass123456',
            'password2': 'testpass123456'
        }
        form = UserRegistrationForm(data=form_data)
        self.assertFalse(form.is_valid())

    def test_phlebotomist_form_valid(self):
        """Test valid phlebotomist form"""
        form_data = {
            'name': 'Dr Jane Doe',
            'email': 'jane@example.com',
            'phone': '+1234567890',
            'area': 'Westside'
        }
        form = PhlebotomistForm(data=form_data)
        self.assertTrue(form.is_valid())

    def test_phlebotomist_form_invalid_phone(self):
        """Test phlebotomist form with invalid phone"""
        form_data = {
            'name': 'Dr Jane Doe',
            'email': 'jane@example.com',
            'phone': '123',  # Too short
            'area': 'Westside'
        }
        form = PhlebotomistForm(data=form_data)
        self.assertFalse(form.is_valid())

    def test_covid_test_form_valid(self):
        """Test valid COVID test booking form"""
        form_data = {
            'full_name': 'John Doe',
            'mobile_number': '+1234567890',
            'address': '123 Main Street'
        }
        form = CovidTestForm(data=form_data)
        self.assertTrue(form.is_valid())

    def test_covid_test_form_invalid_name(self):
        """Test COVID test form with invalid name (contains numbers)"""
        form_data = {
            'full_name': 'John123',
            'mobile_number': '+1234567890',
            'address': '123 Main Street'
        }
        form = CovidTestForm(data=form_data)
        self.assertFalse(form.is_valid())


class ViewTests(TestCase):
    """Test suite for views"""

    def setUp(self):
        """Set up test client and users"""
        self.client = Client()
        
        # Create regular user
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123',
            first_name='Test',
            last_name='User'
        )
        
        # Create admin user
        self.admin = User.objects.create_user(
            username='admin',
            email='admin@example.com',
            password='admin123',
            is_staff=True,
            is_superuser=True
        )

    def test_home_page_loads(self):
        """Test home page loads successfully"""
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'covid/home.html')

    def test_login_page_loads(self):
        """Test login page loads successfully"""
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'covid/login.html')

    def test_register_page_loads(self):
        """Test registration page loads successfully"""
        response = self.client.get(reverse('register'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'covid/register.html')

    def test_user_login_success(self):
        """Test successful user login"""
        response = self.client.post(reverse('login'), {
            'username': 'testuser',
            'password': 'testpass123'
        })
        self.assertEqual(response.status_code, 302)  # Redirect after login

    def test_user_login_failure(self):
        """Test failed user login"""
        response = self.client.post(reverse('login'), {
            'username': 'testuser',
            'password': 'wrongpassword'
        })
        self.assertEqual(response.status_code, 200)  # Stay on login page

    def test_dashboard_requires_login(self):
        """Test that dashboard requires authentication"""
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 302)  # Redirect to login

    def test_user_dashboard_access(self):
        """Test authenticated user can access dashboard"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'covid/user_dashboard.html')

    def test_admin_dashboard_requires_staff(self):
        """Test that admin dashboard requires staff privileges"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('admin_dashboard'))
        self.assertEqual(response.status_code, 302)  # Redirect (forbidden)

    def test_admin_dashboard_access(self):
        """Test staff user can access admin dashboard"""
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('admin_dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'covid/admin_dashboard.html')

    def test_book_test_requires_login(self):
        """Test that booking test requires authentication"""
        response = self.client.get(reverse('book_test'))
        self.assertEqual(response.status_code, 302)  # Redirect to login

    def test_book_test_page_loads_for_user(self):
        """Test authenticated user can access book test page"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('book_test'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'covid/book_test.html')

    def test_manage_phlebotomist_requires_admin(self):
        """Test that managing phlebotomists requires admin privileges"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('manage_phlebotomist'))
        self.assertEqual(response.status_code, 302)  # Redirect (forbidden)


class IntegrationTests(TestCase):
    """Integration tests for complete workflows"""

    def setUp(self):
        """Set up test data"""
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )

    def test_complete_user_registration_flow(self):
        """Test complete user registration workflow"""
        response = self.client.post(reverse('register'), {
            'username': 'newuser',
            'first_name': 'New',
            'last_name': 'User',
            'email': 'newuser@example.com',
            'password1': 'testpass123456',
            'password2': 'testpass123456'
        })
        
        # Should redirect after successful registration
        self.assertEqual(response.status_code, 302)
        
        # User should be created
        self.assertTrue(User.objects.filter(username='newuser').exists())

    def test_complete_test_booking_flow(self):
        """Test complete test booking workflow"""
        self.client.login(username='testuser', password='testpass123')
        
        response = self.client.post(reverse('book_test'), {
            'full_name': 'Test User',
            'mobile_number': '+1234567890',
            'address': '123 Test Street'
        })
        
        # Should redirect after successful booking
        self.assertEqual(response.status_code, 302)
        
        # Test should be created
        self.assertEqual(CovidTest.objects.count(), 1)
        test = CovidTest.objects.first()
        self.assertEqual(test.user, self.user)
        self.assertEqual(test.status, 'Pending')

