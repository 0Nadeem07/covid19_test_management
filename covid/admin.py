from django.contrib import admin
from .models import Phlebotomist, CovidTest, Notification


@admin.register(Phlebotomist)
class PhlebotomistAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'area', 'created_at')
    search_fields = ('name', 'email', 'phone', 'area')
    list_filter = ('area', 'created_at')


@admin.register(CovidTest)
class CovidTestAdmin(admin.ModelAdmin):
    list_display = ('order_number', 'full_name', 'mobile_number', 'status', 'result', 'test_date', 'phlebotomist')
    search_fields = ('order_number', 'full_name', 'mobile_number')
    list_filter = ('status', 'result', 'test_date')
    readonly_fields = ('order_number', 'test_date')


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('message', 'created_at', 'seen', 'linked_test', 'user')
    list_filter = ('seen', 'created_at')
    search_fields = ('message',)

