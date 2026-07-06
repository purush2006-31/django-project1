from django.urls import path
from . import views

urlpatterns = [
    path('', views.faculty),
    path('details/', views.faculty_details),
    path('profile/', views.faculty_profile),
    path('<str:name>/', views.faculty_name),
    path('home/', views.faculty_home),
]