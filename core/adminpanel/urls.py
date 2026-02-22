from django.urls import path
from .views import system_metrics,admin_login

urlpatterns = [
    path("login/", admin_login),
    path("metrics/", system_metrics),
]