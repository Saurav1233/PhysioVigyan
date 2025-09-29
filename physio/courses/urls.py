from django.urls import path
from courses.views.homepage import home 
from .views.courses import course_page
from .views.checkout import checkout



app_name = 'courses'  

urlpatterns = [
    path('', home, name='home'), 
     path('<str:slug>/', course_page, name='course_page'),
    path('checkout/<str:slug>/', checkout, name='checkout'),
]


