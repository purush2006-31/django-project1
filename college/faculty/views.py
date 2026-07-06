from django.shortcuts import render
from django.http import JsonResponse

def faculty(request):
    return JsonResponse({"message": "This is Faculty"})

def faculty_details(request):
    return JsonResponse({"message": "Faculty Details Page"})

def faculty_profile(request):
    return JsonResponse({"message": "Faculty Profile Page"})

def faculty_name(request, name):
    return JsonResponse({"Faculty Name": name})

def faculty_home(request):
    return render(request, 'faculty_home.html')
