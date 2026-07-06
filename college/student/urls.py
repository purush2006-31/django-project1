from django.urls import path
from . import views

urlpatterns = [
    path('', views.student),
    path('details/', views.student_details),
    path('profile/', views.student_profile),
    path('<int:id>/', views.student_id),
    path('home/', views.student_home),
]