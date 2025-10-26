from django.urls import path
from .views import RegisterView, LoginView, UserProfileView ,PasswordReserRequestView , PasswordReserConfirmView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('profile/', UserProfileView.as_view(), name='profile'),
    path('password-reset/', PasswordReserRequestView.as_view(), name='password_reset'),
    path('password-reset-confirm/', PasswordReserConfirmView.as_view(), name='password_reset_confirm'),

]
