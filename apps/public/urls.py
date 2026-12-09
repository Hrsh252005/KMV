from django.urls import path
from . import views

app_name = 'public'

urlpatterns = [
    path('', views.home, name='home'),
    path('guides/', views.guides_library, name='guides_library'),
    path('guides/unlock/', views.capture_guide_lead, name='capture_guide_lead'),
]
