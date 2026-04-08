from django.contrib import admin
from .models import Doctor_Information,Category,Sub_Category,Category1,Sub_Category1
from .import models

class Doctor_Info(admin.ModelAdmin):
    list_display = ('Employee_id', 'full_name', 'gender', 'mobile_number')
    list_filter = ('full_name',)
    search_fields = ('Employee_id', 'full_name','mobile_number')
    list_display_links = ('full_name', 'Employee_id')
    # list_editable = ('is_active',)
    ordering = ('full_name',)
    # exclude = ('consultation_languages',)

admin.site.register(Doctor_Information,Doctor_Info)
admin.site.register(Category)
admin.site.register(Sub_Category)
admin.site.register(Category1)
admin.site.register(Sub_Category1)