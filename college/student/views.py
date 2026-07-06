from django.shortcuts import render
from django.http import JsonResponse

def student(request):
    return JsonResponse({"message": "This is Student"})

def student_details(request):
    return JsonResponse({"message": "Student Details Page"})

def student_profile(request):
    return JsonResponse({"message": "Student Profile Page"})

def student_id(request, id):
    return JsonResponse({"Student ID": id})

def student_home(request):
    return render(request, 'student_home.html')
