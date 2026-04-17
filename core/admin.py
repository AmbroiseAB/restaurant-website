from django.contrib import admin
from .models import Category, MenuItem, Workspace, ContactMessage, Booking

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'is_available']
    list_filter = ['category', 'is_available']
    search_fields = ['name', 'description']

@admin.register(Workspace)
class WorkspaceAdmin(admin.ModelAdmin):
    list_display = ['name', 'price_per_hour']
    search_fields = ['name']
    ordering = ['name']

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'created_at']
    search_fields = ['name', 'email', 'subject']
    readonly_fields = ['created_at']

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['name', 'workspace', 'date', 'status', 'created_at']
    list_filter = ['status', 'workspace', 'date']
    search_fields = ['name', 'email', 'phone']
    date_hierarchy = 'date'
    ordering = ['-created_at']
