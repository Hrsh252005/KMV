# apps/portal/urls.py
from django.contrib.auth import views as auth_views
from django.urls import path, reverse_lazy
from . import views

app_name = 'portal'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('vault/upload/', views.upload_document, name='upload_document'),
    path('vault/delete/<int:doc_id>/', views.delete_document, name='delete_document'),
    path('login/', views.client_login, name='login'),
    path('register/', views.client_register, name='register'),
    path('logout/', views.client_logout, name='logout'),

    # Password Reset Workflow
    path(
        'password-reset/',
        auth_views.PasswordResetView.as_view(
            template_name='portal/password_reset.html',
            email_template_name='portal/emails/password_reset_email.txt',
            subject_template_name='portal/emails/password_reset_subject.txt',
            success_url=reverse_lazy('portal:password_reset_done'),
        ),
        name='password_reset',
    ),
    path(
        'password-reset/done/',
        auth_views.PasswordResetDoneView.as_view(
            template_name='portal/password_reset_done.html',
        ),
        name='password_reset_done',
    ),
    path(
        'password-reset/confirm/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(
            template_name='portal/password_reset_confirm.html',
            success_url=reverse_lazy('portal:password_reset_complete'),
        ),
        name='password_reset_confirm',
    ),
    path(
        'password-reset/complete/',
        auth_views.PasswordResetCompleteView.as_view(
            template_name='portal/password_reset_complete.html',
        ),
        name='password_reset_complete',
    ),
]
