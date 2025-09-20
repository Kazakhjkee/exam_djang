"""Admin registrations for ads app."""
from django.contrib import admin
from .models import Advertisement, Comment

@admin.register(Advertisement)
class AdvertisementAdmin(admin.ModelAdmin):
    """Admin config for Advertisement model."""
    list_display = ('id', 'title', 'author', 'created_at', 'updated_at')
    list_filter = ('created_at', 'author')
    search_fields = ('title', 'body')

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    """Admin config for Comment model."""
    list_display = ('id', 'ad', 'author', 'created_at')
    list_filter = ('created_at', 'author')
    search_fields = ('body',)
