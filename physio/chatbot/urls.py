from django.urls import path
from . import views

urlpatterns = [
    path("", views.chat_ui, name="chat_ui"),
    path("send/", views.send_message, name="send_message"),
    path("admin-response/", views.admin_response, name="admin_response"),
]
