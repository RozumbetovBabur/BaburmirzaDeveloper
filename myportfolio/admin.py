from django.contrib import admin
from .models import ContactMessage

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "message", "created_at")
    search_fields = ("name", "phone")   # qidiruv qo‘shiladi
    list_filter = ("created_at",)       # vaqt bo‘yicha filtr qo‘shiladi
