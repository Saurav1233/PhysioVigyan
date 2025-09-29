from django.contrib import admin
from .models import ChatMessage

class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ["user", "message", "response", "is_admin", "timestamp"]
    search_fields = ["user__username", "message", "response"]
    list_filter = ["is_admin"]

admin.site.register(ChatMessage, ChatMessageAdmin)
