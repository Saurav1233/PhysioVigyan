from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
import json
from .models import ChatMessage

@login_required
def chat_ui(request):
    messages = ChatMessage.objects.all().order_by("timestamp")
    return render(request, "chatbot/chat.html", {"messages": messages})

@csrf_exempt
@login_required
def send_message(request):
    if request.method == "POST":
        data = json.loads(request.body)
        message = data.get("message", "")
        if message:
            ChatMessage.objects.create(user=request.user, message=message, is_admin=False)
        return JsonResponse({"success": True})
    return JsonResponse({"success": False})

@csrf_exempt
@login_required
def admin_response(request):
    if request.method == "POST" and request.user.is_staff:
        data = json.loads(request.body)
        message_id = data.get("message_id")
        response = data.get("response", "")
        if message_id and response:
            chat_msg = ChatMessage.objects.get(id=message_id)
            chat_msg.response = response
            chat_msg.is_admin = True
            chat_msg.save()
        return JsonResponse({"success": True})
    return JsonResponse({"success": False})
