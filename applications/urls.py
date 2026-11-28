
from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from django.contrib.auth import views as auth_views
urlpatterns = [
    path('add/', views.add_application, name='add_application'),
    path('applications/', views.application_list, name='application_list'),
    path('edit/<int:id>/', views.edit_application, name='edit_application'),
    path('delete/<int:id>/', views.delete_application, name='delete_application'),
    path('dashboard/', views.dashboard, name='dashboard'),

    path('view/<int:id>/', views.view_application, name='view_application'),
    path('export/', views.export_applications, name='export_applications'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('profile/', views.profile, name='profile'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),
    path(
    'change-password/',
    auth_views.PasswordChangeView.as_view(
        template_name='applications/change_password.html',
        success_url='/password-changed/'
    ),
    name='change_password'
),
path(
    'password-changed/',
    auth_views.PasswordChangeDoneView.as_view(
        template_name='applications/password_changed.html'
    ),
    name='password_changed'
),
path(
    'forgot-password/',
    auth_views.PasswordResetView.as_view(
        template_name='applications/forgot_password.html',
        email_template_name='applications/password_reset_email.html',
        success_url='/password-reset-sent/'
    ),
    name='password_reset'
),
path(
    'password-reset-sent/',
    auth_views.PasswordResetDoneView.as_view(
        template_name='applications/password_reset_sent.html'
    ),
    name='password_reset_done'
),
path(
    'reset/<uidb64>/<token>/',
    auth_views.PasswordResetConfirmView.as_view(
        template_name='applications/password_reset_confirm.html',
        success_url='/password-reset-complete/'
    ),
    name='password_reset_confirm'
),
path(
    'password-reset-complete/',
    auth_views.PasswordResetCompleteView.as_view(
        template_name='applications/password_reset_complete.html'
    ),
    name='password_reset_complete'
),

    
]
