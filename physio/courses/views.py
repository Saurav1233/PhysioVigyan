from django.shortcuts import render, get_object_or_404
from .models import Course, Video

def course_page(request, slug):
    course = get_object_or_404(Course, slug=slug)

    # Get current video based on query param 'lecture'
    lecture_param = request.GET.get('lecture')
    if lecture_param:
        try:
            current_video = int(lecture_param)
            video_obj = course.video_set.get(serial_number=current_video)
        except (ValueError, Video.DoesNotExist):
            video_obj = course.video_set.first()
            current_video = video_obj.serial_number
    else:
        video_obj = course.video_set.first()
        current_video = video_obj.serial_number

    # Extract YouTube video ID
    video_id = video_obj.video_url.split('=')[-1]  # assumes URL like https://www.youtube.com/watch?v=xxxx

    context = {
        'course': course,
        'video_id': video_id,
        'current_video': current_video
    }
    return render(request, 'courses/course_page.html', context)
