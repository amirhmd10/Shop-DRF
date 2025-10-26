from django.urls import path
from .views import StartPaymentView, VerifyPaymentView

urlpatterns = [
    path('start/', StartPaymentView.as_view(), name='start-payment'),
    path('verify/', VerifyPaymentView.as_view(), name='verify-payment'),
]
