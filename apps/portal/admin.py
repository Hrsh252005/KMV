from django.contrib import admin
from .models import VaultDocument

@admin.register(VaultDocument)
class VaultDocumentAdmin(admin.ModelAdmin):
    list_display = ('client', 'category', 'original_filename', 'status', 'uploaded_at')
    list_filter = ('category', 'status', 'uploaded_at')
    search_fields = ('client__email', 'original_filename')

