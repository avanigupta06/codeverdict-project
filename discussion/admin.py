from django.contrib import admin
from .models import DiscussionPost, DiscussionComment

@admin.register(DiscussionPost)
class DiscussionPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'problem', 'created_at')
    search_fields = ('title', 'content', 'user__username')
    list_filter = ('created_at',)


@admin.register(DiscussionComment)
class DiscussionCommentAdmin(admin.ModelAdmin):
    list_display = ('post', 'user', 'created_at')
    search_fields = ('content', 'user__username')
    list_filter = ('created_at',)