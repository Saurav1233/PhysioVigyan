from courses.models import Course, Video
from django.shortcuts import render, get_object_or_404, redirect
from django.http import Http404, HttpResponse

def course_page(request, slug):
   course = get_object_or_404(Course, slug=slug)
   videos = course.video_set.all().order_by("serial_number")
   
   serial_number = request.GET.get('lecture')
   video = None
   
   if serial_number:
       try:
           video = Video.objects.get(serial_number=serial_number, course=course)
           if not request.user.is_authenticated and not video.is_preview:
               return redirect("login")
       except Video.DoesNotExist:
           video = videos.first()  # Fall back to first video if not found
           
   else:
       video = videos.first()  # Show first video when no lecture specified
       
   context = {
       "course": course,
       "video": video,
       "videos": videos
   }
   
   return render(request, "courses/course_page.html", context)