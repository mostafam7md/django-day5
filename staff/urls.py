from django.urls import path
from .views import SignupView, StaffView

urlpatterns = [
    path('signup/', SignupView.as_view(), name='signup'),
    path('staff/', StaffView.as_view(), name='staff'),
]
