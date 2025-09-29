from courses.models import Course, Video
from django.shortcuts import render, get_object_or_404, redirect
from django.http import Http404, HttpResponse

def checkout(request, slug):
    course = get_object_or_404(Course, slug=slug)
    
    if not request.user.is_authenticated:
        return redirect('login')
        
    context = {
        "course": course,
    }
    
    return render(request, "courses/check_out.html", context=context)