from django.contrib import admin
from .models import CustomUser, Task
from django.contrib.auth.admin import UserAdmin

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ['username', 'role']

admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(Task)