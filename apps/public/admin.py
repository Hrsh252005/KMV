from django.contrib import admin
from .models import GuideLead

@admin.register(GuideLead)
class GuideLeadAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'email', 'guide_slug', 'created_at')
    list_filter = ('guide_slug', 'created_at')
    search_fields = ('first_name', 'email')