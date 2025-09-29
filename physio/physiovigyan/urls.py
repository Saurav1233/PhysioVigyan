from django.contrib import admin  
from django.urls import path, include
from courses.views.auth import SignupView, LoginView, signout
from courses.views.homepage import home
from courses.views.courses import course_page
from courses.views.checkout import checkout
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('courses/', include(('courses.urls', 'courses'), namespace='courses')),
    path('', home, name='home'),
    path('signup/', SignupView.as_view(), name='signup'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', signout, name='logout'),
    path('course/<str:slug>/', course_page, name='course_page'),
    path('check_out/<str:slug>/', checkout, name='checkout'),
    path('chat/', include('chatbot.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)