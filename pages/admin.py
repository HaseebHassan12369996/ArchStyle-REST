from django.contrib import admin
from .models import ArchitectureStyle

@admin.register(ArchitectureStyle)
class ArchitectureStyleAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'updated_at')
    search_fields = ('name', 'category')
    list_filter = ('category',)
