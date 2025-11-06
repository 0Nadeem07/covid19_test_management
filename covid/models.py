from django.db import models
from django.contrib.auth.models import User
from django.core.validators import RegexValidator
import random
import string


class Phlebotomist(models.Model):
    """Model for phlebotomists who collect test samples"""
    name = models.CharField(
        max_length=100,
        validators=[
            RegexValidator(
                regex=r'^[a-zA-Z\s]+$',
                message='Name should only contain letters and spaces'
            )
        ]
    )
    email = models.EmailField(
        unique=True,
        validators=[
            RegexValidator(
                regex=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$',
                message='Enter a valid email address'
            )
        ]
    )
    phone = models.CharField(
        max_length=15,
        validators=[
            RegexValidator(
                regex=r'^\+?1?\d{9,15}$',
                message='Phone number must be between 9 to 15 digits'
            )
        ]
    )
    area = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} ({self.area})"


class CovidTest(models.Model):
    """Model for COVID-19 test records"""
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Assigned', 'Assigned'),
        ('Collected', 'Collected'),
        ('Completed', 'Completed'),
    ]
    
    RESULT_CHOICES = [
        ('', 'Awaiting Results'),
        ('Positive', 'Positive'),
        ('Negative', 'Negative'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='covid_tests')
    phlebotomist = models.ForeignKey(
        Phlebotomist, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='assigned_tests'
    )
    
    order_number = models.CharField(max_length=20, unique=True, editable=False)
    
    # Patient details
    full_name = models.CharField(
        max_length=100,
        validators=[
            RegexValidator(
                regex=r'^[a-zA-Z\s]+$',
                message='Name should only contain letters and spaces'
            )
        ]
    )
    mobile_number = models.CharField(
        max_length=15,
        validators=[
            RegexValidator(
                regex=r'^\+?1?\d{9,15}$',
                message='Mobile number must be between 9 to 15 digits'
            )
        ]
    )
    address = models.TextField()
    
    test_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    result = models.CharField(max_length=20, choices=RESULT_CHOICES, blank=True, default='')
    
    # Additional fields
    remarks = models.TextField(blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-test_date']

    def save(self, *args, **kwargs):
        if not self.order_number:
            # Generate unique order number
            self.order_number = self.generate_order_number()
        super().save(*args, **kwargs)

    def generate_order_number(self):
        """Generate a unique order number"""
        while True:
            order_num = 'COVID' + ''.join(random.choices(string.digits, k=10))
            if not CovidTest.objects.filter(order_number=order_num).exists():
                return order_num

    def __str__(self):
        return f"{self.order_number} - {self.full_name} ({self.status})"


class Notification(models.Model):
    """Model for system notifications"""
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    seen = models.BooleanField(default=False)
    linked_test = models.ForeignKey(
        CovidTest, 
        on_delete=models.CASCADE, 
        related_name='notifications',
        null=True,
        blank=True
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='notifications',
        null=True,
        blank=True
    )

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Notification: {self.message[:50]}"

