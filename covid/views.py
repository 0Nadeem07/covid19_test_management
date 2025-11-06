from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Q, Count
from django.utils import timezone
from datetime import datetime
from .models import CovidTest, Phlebotomist, Notification
from .forms import (
    UserRegistrationForm, CovidTestForm, PhlebotomistForm, 
    AssignTestForm, ReportSearchForm, DateRangeForm
)


def home(request):
    """Homepage view"""
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('admin_dashboard')
        return redirect('dashboard')
    return render(request, 'covid/home.html')


def register_user(request):
    """User registration view"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful! Welcome to COVID-19 Testing System.')
            return redirect('dashboard')
        else:
            messages.error(request, 'Registration failed. Please correct the errors below.')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'covid/register.html', {'form': form})


def login_user(request):
    """User login view"""
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('admin_dashboard')
        return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.get_full_name() or user.username}!')
            
            if user.is_staff:
                return redirect('admin_dashboard')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'covid/login.html')


@login_required
def logout_user(request):
    """User logout view"""
    logout(request)
    messages.success(request, 'You have been successfully logged out.')
    return redirect('home')


@login_required
def user_dashboard(request):
    """User dashboard view"""
    if request.user.is_staff:
        return redirect('admin_dashboard')
    
    tests = CovidTest.objects.filter(user=request.user)
    
    context = {
        'tests': tests,
        'total_tests': tests.count(),
        'pending_tests': tests.filter(status='Pending').count(),
        'completed_tests': tests.filter(status='Completed').count(),
        'positive_results': tests.filter(result='Positive').count(),
        'negative_results': tests.filter(result='Negative').count(),
    }
    
    return render(request, 'covid/user_dashboard.html', context)


def is_admin(user):
    """Check if user is admin/staff"""
    return user.is_staff


@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    """Admin dashboard view"""
    tests = CovidTest.objects.all()
    notifications = Notification.objects.filter(seen=False)
    
    context = {
        'total_tests': tests.count(),
        'pending_tests': tests.filter(status='Pending').count(),
        'assigned_tests': tests.filter(status='Assigned').count(),
        'collected_tests': tests.filter(status='Collected').count(),
        'completed_tests': tests.filter(status='Completed').count(),
        'positive_results': tests.filter(result='Positive').count(),
        'negative_results': tests.filter(result='Negative').count(),
        'total_phlebotomists': Phlebotomist.objects.count(),
        'recent_tests': tests[:10],
        'unread_notifications': notifications.count(),
    }
    
    return render(request, 'covid/admin_dashboard.html', context)


@login_required
def book_test(request):
    """Book COVID-19 test view"""
    if request.method == 'POST':
        form = CovidTestForm(request.POST)
        if form.is_valid():
            test = form.save(commit=False)
            test.user = request.user
            test.save()
            
            # Create notification for admin
            Notification.objects.create(
                message=f'New test booking by {test.full_name} (Order: {test.order_number})',
                linked_test=test,
                seen=False
            )
            
            messages.success(
                request, 
                f'Test booked successfully! Your order number is: {test.order_number}. Please save this for future reference.'
            )
            return redirect('dashboard')
        else:
            messages.error(request, 'Failed to book test. Please correct the errors below.')
    else:
        # Pre-fill form with user data if available
        initial_data = {}
        if request.user.first_name and request.user.last_name:
            initial_data['full_name'] = f"{request.user.first_name} {request.user.last_name}"
        
        form = CovidTestForm(initial=initial_data)
    
    return render(request, 'covid/book_test.html', {'form': form})


@login_required
def view_report(request):
    """View test report by searching"""
    test = None
    
    if request.method == 'POST':
        form = ReportSearchForm(request.POST)
        if form.is_valid():
            search_query = form.cleaned_data['search_query']
            
            # Search by order number, name, or mobile
            tests = CovidTest.objects.filter(
                Q(order_number__icontains=search_query) |
                Q(full_name__icontains=search_query) |
                Q(mobile_number__icontains=search_query)
            )
            
            # If not admin, only show user's own tests
            if not request.user.is_staff:
                tests = tests.filter(user=request.user)
            
            if tests.exists():
                test = tests.first()
                messages.success(request, 'Test report found!')
            else:
                messages.error(request, 'No test found with the given information.')
    else:
        form = ReportSearchForm()
    
    return render(request, 'covid/view_report.html', {'form': form, 'test': test})


@login_required
@user_passes_test(is_admin)
def manage_phlebotomist(request):
    """Manage phlebotomists (CRUD)"""
    phlebotomists = Phlebotomist.objects.all()
    form = PhlebotomistForm()
    edit_id = None
    
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'add':
            form = PhlebotomistForm(request.POST)
            if form.is_valid():
                form.save()
                messages.success(request, 'Phlebotomist added successfully!')
                return redirect('manage_phlebotomist')
            else:
                messages.error(request, 'Failed to add phlebotomist. Please correct the errors.')
        
        elif action == 'edit':
            edit_id = request.POST.get('edit_id')
            phlebotomist = get_object_or_404(Phlebotomist, id=edit_id)
            form = PhlebotomistForm(request.POST, instance=phlebotomist)
            if form.is_valid():
                form.save()
                messages.success(request, 'Phlebotomist updated successfully!')
                return redirect('manage_phlebotomist')
            else:
                messages.error(request, 'Failed to update phlebotomist.')
        
        elif action == 'delete':
            delete_id = request.POST.get('delete_id')
            phlebotomist = get_object_or_404(Phlebotomist, id=delete_id)
            phlebotomist.delete()
            messages.success(request, 'Phlebotomist deleted successfully!')
            return redirect('manage_phlebotomist')
    
    # Handle edit mode
    if 'edit' in request.GET:
        edit_id = request.GET.get('edit')
        phlebotomist = get_object_or_404(Phlebotomist, id=edit_id)
        form = PhlebotomistForm(instance=phlebotomist)
    
    context = {
        'phlebotomists': phlebotomists,
        'form': form,
        'edit_id': edit_id
    }
    
    return render(request, 'covid/manage_phlebotomist.html', context)


@login_required
@user_passes_test(is_admin)
def assign_test(request, test_id):
    """Assign test to phlebotomist and update status"""
    test = get_object_or_404(CovidTest, id=test_id)
    
    if request.method == 'POST':
        form = AssignTestForm(request.POST, instance=test)
        if form.is_valid():
            updated_test = form.save()
            
            # Create notification for user
            status_msg = f'Your test (Order: {updated_test.order_number}) status has been updated to: {updated_test.status}'
            if updated_test.result:
                status_msg += f'. Result: {updated_test.result}'
            
            Notification.objects.create(
                message=status_msg,
                linked_test=updated_test,
                user=updated_test.user,
                seen=False
            )
            
            messages.success(request, 'Test updated successfully!')
            return redirect('admin_dashboard')
        else:
            messages.error(request, 'Failed to update test.')
    else:
        form = AssignTestForm(instance=test)
    
    context = {
        'form': form,
        'test': test
    }
    
    return render(request, 'covid/assign_test.html', context)


@login_required
@user_passes_test(is_admin)
def generate_report(request):
    """Generate reports with filters"""
    tests = CovidTest.objects.all()
    search_form = ReportSearchForm()
    date_form = DateRangeForm()
    
    # Apply filters
    if request.method == 'GET':
        # Date range filter
        start_date = request.GET.get('start_date')
        end_date = request.GET.get('end_date')
        
        if start_date:
            try:
                start_date_obj = datetime.strptime(start_date, '%Y-%m-%d').date()
                tests = tests.filter(test_date__date__gte=start_date_obj)
            except ValueError:
                pass
        
        if end_date:
            try:
                end_date_obj = datetime.strptime(end_date, '%Y-%m-%d').date()
                tests = tests.filter(test_date__date__lte=end_date_obj)
            except ValueError:
                pass
        
        # Search filter
        search_query = request.GET.get('search_query')
        if search_query:
            tests = tests.filter(
                Q(order_number__icontains=search_query) |
                Q(full_name__icontains=search_query) |
                Q(mobile_number__icontains=search_query)
            )
    
    # Statistics
    stats = {
        'total': tests.count(),
        'pending': tests.filter(status='Pending').count(),
        'assigned': tests.filter(status='Assigned').count(),
        'collected': tests.filter(status='Collected').count(),
        'completed': tests.filter(status='Completed').count(),
        'positive': tests.filter(result='Positive').count(),
        'negative': tests.filter(result='Negative').count(),
    }
    
    context = {
        'tests': tests,
        'search_form': search_form,
        'date_form': date_form,
        'stats': stats,
    }
    
    return render(request, 'covid/generate_report.html', context)


@login_required
def view_notifications(request):
    """View notifications"""
    if request.user.is_staff:
        notifications = Notification.objects.filter(user__isnull=True)
    else:
        notifications = Notification.objects.filter(user=request.user)
    
    # Mark all as seen
    notifications.filter(seen=False).update(seen=True)
    
    context = {
        'notifications': notifications
    }
    
    return render(request, 'covid/notifications.html', context)

