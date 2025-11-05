from django.urls import path
from . import views

urlpatterns = [
    path('', views.form, name='form'),
    path('send_email/', views.email, name='send_email'),
]