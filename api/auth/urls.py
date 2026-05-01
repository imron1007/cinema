from django.urls import path

from . import views

urlpatterns = [
    path('register/', views.register),
    path('login/', views.login),
    path('logout/', views.logout),
    path('delete-account/', views.delete_account),
    path('profile/', views.ProfileAPIView.as_view()),
    path('change-password/', views.change_password),
    path('verify-otp/', views.VerifyOTPView.as_view()),
    path('request-otp/', views.RequestOTPView.as_view()),
    path('reset-password/', views.ResetPasswordView.as_view()),
]