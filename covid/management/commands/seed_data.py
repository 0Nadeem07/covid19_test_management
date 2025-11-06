from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from covid.models import Phlebotomist, CovidTest, Notification
import random


class Command(BaseCommand):
    help = 'Seeds the database with sample data for testing'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.SUCCESS('Starting database seeding...'))

        # Clear existing data (optional)
        self.stdout.write('Clearing existing data...')
        CovidTest.objects.all().delete()
        Notification.objects.all().delete()
        Phlebotomist.objects.all().delete()
        User.objects.filter(is_superuser=False).delete()

        # Create Admin User
        self.stdout.write('Creating admin user...')
        admin_user, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'first_name': 'Admin',
                'last_name': 'User',
                'email': 'admin@covid19.com',
                'is_staff': True,
                'is_superuser': True
            }
        )
        if created:
            admin_user.set_password('admin123')
            admin_user.save()
            self.stdout.write(self.style.SUCCESS(f'✓ Admin user created (username: admin, password: admin123)'))
        else:
            self.stdout.write(self.style.WARNING('✓ Admin user already exists'))

        # Create Sample Users
        self.stdout.write('Creating sample users...')
        users_data = [
            {
                'username': 'john_doe',
                'first_name': 'John',
                'last_name': 'Doe',
                'email': 'john.doe@example.com',
                'password': 'password123'
            },
            {
                'username': 'jane_smith',
                'first_name': 'Jane',
                'last_name': 'Smith',
                'email': 'jane.smith@example.com',
                'password': 'password123'
            },
            {
                'username': 'michael_brown',
                'first_name': 'Michael',
                'last_name': 'Brown',
                'email': 'michael.brown@example.com',
                'password': 'password123'
            }
        ]

        users = []
        for user_data in users_data:
            password = user_data.pop('password')
            user, created = User.objects.get_or_create(
                username=user_data['username'],
                defaults=user_data
            )
            if created:
                user.set_password(password)
                user.save()
                users.append(user)
                self.stdout.write(self.style.SUCCESS(f'✓ User created: {user.username}'))
            else:
                users.append(user)
                self.stdout.write(self.style.WARNING(f'✓ User already exists: {user.username}'))

        # Create Phlebotomists
        self.stdout.write('Creating phlebotomists...')
        phlebotomists_data = [
            {
                'name': 'Dr Sarah Johnson',
                'email': 'sarah.johnson@medical.com',
                'phone': '+1234567890',
                'area': 'Downtown Medical Center'
            },
            {
                'name': 'Dr Robert Williams',
                'email': 'robert.williams@healthcare.com',
                'phone': '+1234567891',
                'area': 'Westside Health Clinic'
            },
            {
                'name': 'Dr Emily Davis',
                'email': 'emily.davis@hospital.com',
                'phone': '+1234567892',
                'area': 'Eastside Community Hospital'
            }
        ]

        phlebotomists = []
        for phleb_data in phlebotomists_data:
            phleb, created = Phlebotomist.objects.get_or_create(
                email=phleb_data['email'],
                defaults=phleb_data
            )
            phlebotomists.append(phleb)
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Phlebotomist created: {phleb.name}'))
            else:
                self.stdout.write(self.style.WARNING(f'✓ Phlebotomist already exists: {phleb.name}'))

        # Create Sample Tests
        self.stdout.write('Creating sample COVID-19 tests...')
        statuses = ['Pending', 'Assigned', 'Collected', 'Completed']
        results = ['', '', 'Negative', 'Positive']
        
        addresses = [
            '123 Main Street, Apt 4B, Downtown, City - 10001',
            '456 Oak Avenue, Suite 200, Westside, City - 10002',
            '789 Pine Road, House 5, Eastside, City - 10003',
            '321 Elm Street, Floor 3, Midtown, City - 10004',
            '654 Maple Drive, Villa 12, Uptown, City - 10005'
        ]

        for i in range(5):
            user = random.choice(users)
            test_data = {
                'user': user,
                'full_name': f'{user.first_name} {user.last_name}',
                'mobile_number': f'+123456789{i}',
                'address': addresses[i],
                'status': statuses[i % 4],
            }

            # Assign phlebotomist if status is not Pending
            if test_data['status'] != 'Pending':
                test_data['phlebotomist'] = random.choice(phlebotomists)

            # Add result if status is Completed
            if test_data['status'] == 'Completed':
                test_data['result'] = random.choice(['Positive', 'Negative', 'Negative'])
                test_data['remarks'] = 'Test completed successfully. Results verified.'

            test = CovidTest.objects.create(**test_data)
            self.stdout.write(self.style.SUCCESS(f'✓ Test created: {test.order_number} for {test.full_name}'))

            # Create notification for completed tests
            if test.status == 'Completed':
                Notification.objects.create(
                    message=f'Test {test.order_number} completed. Result: {test.result}',
                    linked_test=test,
                    user=user,
                    seen=False
                )

        # Create admin notifications for pending tests
        pending_tests = CovidTest.objects.filter(status='Pending')
        for test in pending_tests:
            Notification.objects.create(
                message=f'New test request from {test.full_name} (Order: {test.order_number})',
                linked_test=test,
                seen=False
            )

        # Display Summary
        self.stdout.write(self.style.SUCCESS('\n' + '='*50))
        self.stdout.write(self.style.SUCCESS('DATABASE SEEDING COMPLETED!'))
        self.stdout.write(self.style.SUCCESS('='*50))
        self.stdout.write(f'\nSummary:')
        self.stdout.write(f'  • Admin Users: 1')
        self.stdout.write(f'  • Regular Users: {len(users)}')
        self.stdout.write(f'  • Phlebotomists: {len(phlebotomists)}')
        self.stdout.write(f'  • COVID Tests: {CovidTest.objects.count()}')
        self.stdout.write(f'  • Notifications: {Notification.objects.count()}')
        
        self.stdout.write(f'\n' + '='*50)
        self.stdout.write(self.style.WARNING('Login Credentials:'))
        self.stdout.write('='*50)
        self.stdout.write(self.style.SUCCESS('\nAdmin Login:'))
        self.stdout.write('  Username: admin')
        self.stdout.write('  Password: admin123')
        
        self.stdout.write(self.style.SUCCESS('\nUser Logins:'))
        for user in users:
            self.stdout.write(f'  Username: {user.username}')
            self.stdout.write(f'  Password: password123')
            self.stdout.write('')
        
        self.stdout.write(self.style.SUCCESS('\n' + '='*50))
        self.stdout.write(self.style.SUCCESS('You can now run: python manage.py runserver'))
        self.stdout.write(self.style.SUCCESS('='*50 + '\n'))

