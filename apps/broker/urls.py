from django.urls import path
from . import views

app_name = 'broker'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
]
